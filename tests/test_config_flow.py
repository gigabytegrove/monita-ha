"""Tests for Monita server-centric configuration."""

import pytest
from homeassistant import config_entries
from homeassistant.data_entry_flow import FlowResultType, InvalidData
from pytest_homeassistant.common import MockConfigEntry

from custom_components.monita.config_flow import MonitaOptionsFlow
from custom_components.monita.const import (
    CONF_CHANNEL_IDS,
    CONF_CLIENT_TOKEN,
    CONF_CODE,
    CONF_DEFAULT_PRIORITY,
    CONF_INBOUND_ENABLED,
    CONF_SERVER_URL,
    CONF_VERIFY_SSL,
    DEFAULT_PRIORITY,
    DOMAIN,
)

SERVER = "http://monita.local:8080"
CLIENT_TOKEN = "gtfyc.test-private-token"


def _channel_payload(
    channel_id: int = 7,
    name: str = "Security",
    *,
    role: str = "owner",
    allow_member_post: bool = False,
) -> dict:
    return {
        "id": channel_id,
        "name": name,
        "description": f"{name} messages",
        "allowMemberPost": allow_member_post,
        "autoAssign": False,
        "channelType": "notification",
        "receiveNotifications": True,
        "role": role,
        "image": "static/defaultapp.png",
    }


async def _start_user_flow(hass):
    return await hass.config_entries.flow.async_init(
        DOMAIN, context={"source": config_entries.SOURCE_USER}
    )


def _mock_server(aioclient_mock, channels: list[dict]) -> None:
    aioclient_mock.get(f"{SERVER}/health", json={"health": "green"})
    aioclient_mock.get(
        f"{SERVER}/current/user",
        json={"id": 1, "name": "homeassistant"},
    )
    aioclient_mock.get(f"{SERVER}/application", json=channels)


async def test_server_setup_discovers_and_selects_multiple_channels(
    hass, aioclient_mock
):
    """One Monita server entry exposes multiple selected Channels."""
    _mock_server(
        aioclient_mock,
        [
            _channel_payload(7, "Security", role="owner"),
            _channel_payload(8, "Greenhouse", role="publisher"),
            _channel_payload(9, "Archive", role="readonly"),
        ],
    )

    result = await _start_user_flow(hass)
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            CONF_SERVER_URL: SERVER,
            CONF_CLIENT_TOKEN: CLIENT_TOKEN,
            CONF_VERIFY_SSL: True,
        },
    )
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "channels"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {CONF_CHANNEL_IDS: ["7", "8", "9"]},
    )

    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["title"] == "Monita — monita.local:8080"
    assert result["result"].unique_id == f"{SERVER}|server"
    assert result["data"] == {
        CONF_SERVER_URL: SERVER,
        CONF_CLIENT_TOKEN: CLIENT_TOKEN,
        CONF_VERIFY_SSL: True,
    }
    assert result["options"][CONF_CHANNEL_IDS] == [7, 8, 9]
    assert result["options"][CONF_DEFAULT_PRIORITY] == DEFAULT_PRIORITY
    assert result["options"][CONF_INBOUND_ENABLED] is True


async def test_server_setup_rejects_invalid_client_token(hass, aioclient_mock):
    """Server setup validates the client credential before Channel selection."""
    aioclient_mock.get(f"{SERVER}/health", json={"health": "green"})
    aioclient_mock.get(f"{SERVER}/current/user", status=401)

    result = await _start_user_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            CONF_SERVER_URL: SERVER,
            CONF_CLIENT_TOKEN: CLIENT_TOKEN,
            CONF_VERIFY_SSL: True,
        },
    )

    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"
    assert result["errors"] == {"base": "invalid_auth"}


async def test_server_setup_requires_at_least_one_accessible_channel(
    hass, aioclient_mock
):
    """An account with no accessible Channels cannot create an unusable entry."""
    _mock_server(aioclient_mock, [])

    result = await _start_user_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            CONF_SERVER_URL: SERVER,
            CONF_CLIENT_TOKEN: CLIENT_TOKEN,
            CONF_VERIFY_SSL: True,
        },
    )

    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "user"
    assert result["errors"] == {"base": "no_channels"}


async def test_channel_selection_rejects_unknown_channel(hass, aioclient_mock):
    """A stale/unknown Channel ID cannot be saved."""
    _mock_server(aioclient_mock, [_channel_payload(7, "Security")])

    result = await _start_user_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"],
        {
            CONF_SERVER_URL: SERVER,
            CONF_CLIENT_TOKEN: CLIENT_TOKEN,
            CONF_VERIFY_SSL: True,
        },
    )
    with pytest.raises(InvalidData):
        await hass.config_entries.flow.async_configure(
            result["flow_id"],
            {CONF_CHANNEL_IDS: ["99"]},
        )


async def test_manage_channels_refreshes_live_server_list(hass, aioclient_mock):
    """Options UI can rescan Monita and change the exposed Channel set."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        title="Monita — monita.local:8080",
        unique_id=f"{SERVER}|server",
        data={
            CONF_SERVER_URL: SERVER,
            CONF_CLIENT_TOKEN: CLIENT_TOKEN,
            CONF_VERIFY_SSL: True,
        },
        options={
            CONF_CHANNEL_IDS: [7],
            CONF_DEFAULT_PRIORITY: DEFAULT_PRIORITY,
            CONF_INBOUND_ENABLED: True,
        },
        version=3,
    )
    entry.add_to_hass(hass)
    _mock_server(
        aioclient_mock,
        [
            _channel_payload(7, "Security"),
            _channel_payload(8, "Greenhouse", role="publisher"),
        ],
    )

    result = await hass.config_entries.options.async_init(entry.entry_id)
    assert result["type"] is FlowResultType.MENU
    assert "channels" in result["menu_options"]

    result = await hass.config_entries.options.async_configure(
        result["flow_id"],
        {"next_step_id": "channels"},
    )
    assert result["type"] is FlowResultType.FORM
    assert result["step_id"] == "channels"

    result = await hass.config_entries.options.async_configure(
        result["flow_id"],
        {CONF_CHANNEL_IDS: ["7", "8"]},
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert entry.options[CONF_CHANNEL_IDS] == [7, 8]


def test_options_flow_uses_reload_helper():
    """Channel/option changes reload the integration automatically."""
    assert issubclass(MonitaOptionsFlow, config_entries.OptionsFlowWithReload)


async def _submit_code(hass, flow_id, **changes):
    return await hass.config_entries.flow.async_configure(
        flow_id,
        {CONF_SERVER_URL: SERVER, CONF_VERIFY_SSL: True, **changes},
    )


async def test_server_setup_with_code(hass, aioclient_mock):
    """A one-time code is exchanged for a token and never stored."""
    _mock_server(aioclient_mock, [_channel_payload()])
    aioclient_mock.post(
        f"{SERVER}/pairing/redeem", json={"id": 4, "token": CLIENT_TOKEN}
    )
    result = await _start_user_flow(hass)
    result = await _submit_code(hass, result["flow_id"], **{CONF_CODE: "7KQ4-M2XD"})
    assert result["step_id"] == "channels"
    redeemed = [call for call in aioclient_mock.mock_calls if call[0] == "POST"]
    assert len(redeemed) == 1
    assert redeemed[0][2]["kind"] == "home-assistant"
    assert redeemed[0][2]["code"] == "7KQ4-M2XD"

    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_CHANNEL_IDS: ["7"]}
    )
    assert result["type"] is FlowResultType.CREATE_ENTRY
    assert result["data"] == {
        CONF_SERVER_URL: SERVER,
        CONF_CLIENT_TOKEN: CLIENT_TOKEN,
        CONF_VERIFY_SSL: True,
    }


async def test_server_setup_accepts_a_pasted_pairing_link(hass, aioclient_mock):
    """The link behind the QR code fills in both the address and the code."""
    _mock_server(aioclient_mock, [_channel_payload()])
    aioclient_mock.post(
        f"{SERVER}/pairing/redeem", json={"id": 4, "token": CLIENT_TOKEN}
    )
    result = await _start_user_flow(hass)
    result = await _submit_code(
        hass, result["flow_id"], **{CONF_SERVER_URL: f"{SERVER}/pair#7KQ4-M2XD"}
    )
    assert result["step_id"] == "channels"


async def test_code_is_used_once_when_the_form_is_sent_again(hass, aioclient_mock):
    """A later failure does not cost the person a new code."""
    _mock_server(aioclient_mock, [])
    aioclient_mock.post(
        f"{SERVER}/pairing/redeem", json={"id": 4, "token": CLIENT_TOKEN}
    )
    result = await _start_user_flow(hass)
    for code in ("7KQ4-M2XD", "7kq4m2xd"):
        result = await _submit_code(hass, result["flow_id"], **{CONF_CODE: code})
        assert result["errors"] == {"base": "no_channels"}
    assert sum(call[0] == "POST" for call in aioclient_mock.mock_calls) == 1


@pytest.mark.parametrize(
    ("status", "payload", "errors"),
    [
        (404, {"error": "invalid_or_expired_code"}, {CONF_CODE: "invalid_code"}),
        (404, {"error": "Not Found"}, {"base": "code_unsupported"}),
        (429, {}, {"base": "rate_limited"}),
        (500, {}, {"base": "cannot_connect"}),
    ],
)
async def test_code_errors_are_explained(
    hass, aioclient_mock, status, payload, errors
):
    """Every way a code can fail says what to do next."""
    aioclient_mock.post(f"{SERVER}/pairing/redeem", status=status, json=payload)
    result = await _start_user_flow(hass)
    result = await _submit_code(hass, result["flow_id"], **{CONF_CODE: "7KQ4-M2XD"})
    assert result["step_id"] == "user"
    assert result["errors"] == errors


async def test_setup_needs_a_code_or_a_token(hass):
    """An empty form is not sent to the server."""
    result = await _start_user_flow(hass)
    result = await _submit_code(hass, result["flow_id"])
    assert result["errors"] == {"base": "code_required"}


async def test_code_is_not_spent_on_a_server_already_connected(hass, aioclient_mock):
    """The duplicate check runs before the code is redeemed."""
    MockConfigEntry(domain=DOMAIN, unique_id=f"{SERVER}|server").add_to_hass(hass)
    result = await _start_user_flow(hass)
    result = await _submit_code(hass, result["flow_id"], **{CONF_CODE: "7KQ4-M2XD"})
    assert result["type"] is FlowResultType.ABORT
    assert result["reason"] == "already_configured"
    assert not aioclient_mock.mock_calls


async def test_reconnect_with_code(hass, aioclient_mock):
    """A new code replaces a token that Monita no longer accepts."""
    entry = MockConfigEntry(
        domain=DOMAIN,
        version=3,
        unique_id=f"{SERVER}|server",
        data={
            CONF_SERVER_URL: SERVER,
            CONF_CLIENT_TOKEN: "old-token",
            CONF_VERIFY_SSL: True,
        },
        options={CONF_CHANNEL_IDS: [7]},
    )
    entry.add_to_hass(hass)
    _mock_server(aioclient_mock, [_channel_payload()])
    aioclient_mock.post(
        f"{SERVER}/pairing/redeem", json={"id": 4, "token": CLIENT_TOKEN}
    )
    result = await entry.start_reauth_flow(hass)
    result = await hass.config_entries.flow.async_configure(
        result["flow_id"], {CONF_CODE: "7KQ4-M2XD"}
    )
    assert result["reason"] == "reauth_successful"
    assert entry.data[CONF_CLIENT_TOKEN] == CLIENT_TOKEN
