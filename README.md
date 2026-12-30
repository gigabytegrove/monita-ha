# Monita for Home Assistant

[![Add to HACS](https://my.home-assistant.io/badges/hacs_repository.svg)](https://my.home-assistant.io/redirect/hacs_repository/?owner=gigabytegrove&repository=monita-ha&category=integration)
[![GitHub stars](https://img.shields.io/github/stars/gigabytegrove/monita-ha?style=flat&label=Stars)](https://github.com/gigabytegrove/monita-ha/stargazers)
[![GitHub repository](https://img.shields.io/badge/GitHub-Repository-181717?logo=github&logoColor=white)](https://github.com/gigabytegrove/monita-ha)
[![Open issues](https://img.shields.io/github/issues/gigabytegrove/monita-ha)](https://github.com/gigabytegrove/monita-ha/issues)
[![Latest GitHub release](https://img.shields.io/github/v/release/gigabytegrove/monita-ha?label=Release)](https://github.com/gigabytegrove/monita-ha/releases)
[![Donate with PayPal](https://img.shields.io/badge/Donate-PayPal-0070BA?logo=paypal&logoColor=white)](https://paypal.me/gigabytegrove)

<p align="center">
  <img src="branding/MonitaHomeAssistant_Full-01.svg" alt="Monita for Home Assistant" width="720"><br>
  <strong>Monita for Home Assistant</strong>
</p>


A Home Assistant custom integration for **Monita**. It connects Home Assistant directly to the self-hosted Monita notification, messaging, and automation platform.

It provides native Home Assistant notification entities for Monita Channels, image notifications, optional realtime inbound Channel messages, and an authenticated native event bridge for two-way automations.

[![Join the Gigabyte Grove Discord](https://img.shields.io/badge/Discord-Join%20Our%20Community-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/6Nvbc5cjtj)

**Join the Gigabyte Grove community.** Join our [official Discord community](https://discord.gg/6Nvbc5cjtj) to get faster help, connect with other users and developers, suggest features, test upcoming releases, and contribute to the development and continued support of this project.

## Current release

**Monita for Home Assistant 2.0.5** is the canonical-only HACS release. It supports the Monita Server 2.0.0 release train while retaining narrowly scoped compatibility fallback for older supported servers.

It is designed for the current [Monita server](https://github.com/gigabytegrove/monita) target release (**2.0.0**). Direct camera/image delivery into Notification and Chat Channels requires **Monita 1.1.9 or newer**; Monita 1.2.0+ adds per-message collaboration controls and the 24-hour Notification Channel retention policy.

Companion client:

- [Monita for Android](https://github.com/gigabytegrove/monita-android) — latest published APK: **0.3.17** (0.3.19 is under development)

## Documentation

- **[Complete Feature & Usage Guide](docs/FEATURES.md)** — configuration, every supported feature, image-notification behavior, examples, security, troubleshooting-oriented health information, and credential requirements.
- **[Changelog](CHANGELOG.md)** — version-by-version changes and compatibility notes.
- **[Monita Upgrade & Compatibility Guide](docs/REBRANDING.md)** — explains the transition to canonical Monita identifiers and which legacy technical identifiers intentionally remain unchanged.

The README covers installation and the most common workflows. The complete guide is the canonical reference for all supported functionality. The SVG files under `branding/` are the authoritative Monita for Home Assistant artwork. Required PNG copies are direct raster renders of those SVG masters.

## Features

- UI setup through **Settings → Devices & services**
- No `configuration.yaml` changes required
- Standard Home Assistant `notify` entity
- **Push Message** action (`monita.send`) with Channel targeting, priority, Markdown, per-message controls, and advanced extras
- Camera/image notifications that upload real image bytes to Monita for mobile and remote access, including direct delivery into Chat Channels on Monita 1.1.7+
- Exact application-token validation without creating a test notification
- Stable Channel identity on current Monita servers
- One Monita server connection can discover and expose multiple Channels through a client token
- Home Assistant `event` entity containing inbound Channel messages
- Connection-status binary sensor for the inbound WebSocket
- Automatic reconnect with bounded backoff
- Reauthentication and reconfiguration flows
- Optional native Home Assistant pairing with Monita, with no Home Assistant Long-Lived Access Token required
- Authenticated Monita → Home Assistant webhook events and Home Assistant → Monita event forwarding
- Native pairing can be repaired or removed without deleting the normal Monita integration
- Native bridge health sensor with Paired / Connected / Degraded / Repair required visibility
- Bounded retry/backoff for transient Home Assistant → Monita event-delivery failures
- Authenticated remote revoke when native pairing is removed
- Live **Manage Channels** UI to add or remove exposed Channels without adding another integration entry
- Config-entry diagnostics with credentials redacted
- TLS verification control for private/self-signed deployments
- HACS-compatible repository layout
- Legacy protocol fallback for compatible servers without the Monita identity endpoint

### Feature documentation map

Every user-facing feature above is documented in the [Complete Feature & Usage Guide](docs/FEATURES.md):

| Area | Documentation |
| --- | --- |
| Setup, token roles, Channel identity, legacy validation | [Connection and credential model](docs/FEATURES.md#1-connection-and-credential-model) |
| Multiple Monita Channels | [Multiple Channels and Manage Channels](docs/FEATURES.md#2-multiple-channels-and-manage-channels) |
| Standard Home Assistant notify entity | [Standard notify entities](docs/FEATURES.md#3-standard-home-assistant-notify-entities) |
| Push Message, priority, Markdown, extras | [Push Message action](docs/FEATURES.md#4-push-message-action-monitasend) |
| Camera, image entity, and image URL notifications | [Image notifications](docs/FEATURES.md#5-image-notifications) |
| Realtime inbound Channel messages | [Realtime inbound messages](docs/FEATURES.md#6-realtime-inbound-channel-messages) |
| Native bidirectional Home Assistant bridge | [Native pairing](docs/FEATURES.md#7-native-home-assistant-pairing) |
| Connection and native bridge health sensors | [Native bridge health](docs/FEATURES.md#8-native-bridge-health-sensor) |
| Repairs, pairing repair/removal, force-local recovery | [Repairing native pairing](docs/FEATURES.md#9-repairing-native-pairing) |
| Reauthentication and reconfiguration | [Reauthentication](docs/FEATURES.md#11-reauthentication) |
| Default priority and inbound options | [Integration options](docs/FEATURES.md#13-integration-options) |
| TLS, diagnostics, credential redaction, security | [Security model](docs/FEATURES.md#16-security-model) |
| API/server compatibility and feature requirements | [Compatibility](docs/FEATURES.md#17-compatibility) |
| Copyable everyday examples | [Common workflows](docs/FEATURES.md#18-common-workflows) |

## Upgrade compatibility

The Monita identity migration is intentionally non-destructive.

Monita now has its own canonical Home Assistant identity:

- integration domain: `monita`
- component directory: `custom_components/monita`
- canonical automation action: `monita.send`

**v2.0.5 ships only the canonical `monita` integration.** New HACS installs no longer install a predecessor component or display a duplicate integration. Existing Home Assistant installations already migrated to domain `monita` keep their config entry, device/entity identifiers and automations. **If you still have a configuration entry under the historical predecessor domain, do not upgrade directly to v2.0.5.** Make a Home Assistant backup, first use/retain v2.0.1 to complete the one-way domain migration, confirm the working **Monita** entry and automations, and only then upgrade to v2.0.5. Once verified migrated, remove any leftover retired integration directory from `/config/custom_components/`, then restart Home Assistant. Deleting the old component before migration may prevent the old entry from loading.

The underlying HTTP/WebSocket API retains documented legacy compatibility contracts. Literal legacy field names, headers, domains, and wire identifiers that remain are compatibility anchors, not the active product name.

## Requirements

For new installations, Home Assistant connects to **one Monita server** with:

- the Monita server URL
- a **code** from Monita: open **Connections → Connect something → Home Assistant** (the code works once and expires after 10 minutes)
- or, on servers without codes, a Monita **client token** for the account Home Assistant should use
- TLS verification enabled unless you deliberately use a trusted private/self-signed deployment

Home Assistant uses that credential to query the server for every Channel the account can access. You then choose which Channels should be exposed to Home Assistant.

The selected Channel list is not permanent. Open **Settings → Devices & services → Monita → Configure → Manage Channels** at any time to query the server again and add or remove Channels.

Legacy per-Channel application-token entries remain supported so existing installs and automations are not broken.

## Installation and updates

### HACS — recommended

**If you use HACS, install and update Monita for Home Assistant entirely through HACS. You do not need to run shell commands or manually copy files.**

For the first installation, add this repository to HACS as a **Custom repository** with category **Integration**:

```text
https://github.com/gigabytegrove/monita-ha
```

Then install **Monita for Home Assistant** and restart Home Assistant when HACS prompts you.

For later releases:

1. Open **HACS → Integrations → Monita for Home Assistant**.
2. Choose **Update** when a new version is available.
3. Restart Home Assistant if HACS requests it.

Existing Monita config entries, selected Channels, entities, automations, and credentials are preserved across normal HACS updates. Do **not** remove and recreate the integration just to upgrade it.

### Manual installation — only if you are not using HACS

Manual installation is provided for users who deliberately manage custom components themselves. HACS users should use the HACS workflow above instead.

Copy:

```text
custom_components/monita
```

to:

```text
/config/custom_components/monita
```

Existing installations created under the historical component directory can leave that compatibility directory in place during the transition.

Then restart Home Assistant.

## Setup

Open:

**Settings → Devices & services → Add integration → Monita for Home Assistant**

Enter:

- **Server address** — for example `https://push.example.com`
- **Code** — in Monita, open **Connections → Connect something → Home Assistant**
- **Client token** — only if your server doesn't offer codes
- **Check the server's certificate** — keep enabled unless you deliberately use a trusted private certificate that Home Assistant cannot validate

To create a client token by hand, open **Clients → Create Client**, give it a recognizable name such as **Home Assistant**, choose the desired inactivity expiration, create it, and copy the token Monita displays. Paste that token into the Home Assistant setup form.

Home Assistant immediately queries Monita for the Channels that account can access. The next screen is **Choose Channels**, where you can select one, several, or all of them.

For every selected Channel that the account is allowed to post to, Home Assistant creates its own notification entity. Selected read-only Channels remain available to inbound message handling but do not get a push-capable notification entity.

### Managing Channels later

You do not need to add Monita again when the server grows.

Open:

**Settings → Devices & services → Monita → Configure → Manage Channels**

The integration queries Monita live and refreshes the Channel list. Select the Channels you want Home Assistant to expose and save. The integration reloads automatically.

### Native Monita pairing

Native pairing is optional and additive. New server-centric installs continue using the configured Monita client token for Channel discovery and normal Push Message/notify publishing, while native pairing adds a separate authenticated event bridge between Monita and Home Assistant. Legacy per-Channel application-token entries remain supported.

In Monita, create or open a Home Assistant connection using the **Monita for Home Assistant** native integration and generate its one-time pairing code. The code has the form:

```text
12.<random-secret>
```

Then in Home Assistant open the configured **Monita** integration, choose **Configure → Native Home Assistant pairing → Pair with Monita server**, and enter the pairing code.

Home Assistant generates a random private webhook ID automatically. It shows the callback URL it detected and always allows an optional base-URL override, which is useful when Home Assistant chooses an internal address that the Monita server cannot actually reach. If no usable URL can be determined automatically, the override becomes required.

A successful pairing stores only the native integration ID, shared secret, event path, and webhook details in Home Assistant config-entry storage. The one-time pairing code is never stored.

The native bridge supports both directions:

- **Monita → Home Assistant:** Monita posts authenticated payloads to the private HA webhook. The integration validates the Bearer secret and fires the supplied `eventType` on the Home Assistant event bus with the supplied `data`.
- **Home Assistant → Monita:** Home Assistant events are posted to the paired Monita event endpoint using the shared Bearer secret. Monita applies its configured event type, entity ID, field, and value filters before routing matching events into the selected Channel.

Inbound native bridge payloads are events only. They are never converted into arbitrary Home Assistant service calls.

## Sending notifications

Home Assistant creates a separate notification entity for every selected Monita Channel that your account can post to. That means Channels such as **Security**, **Home**, **Greenhouse**, and **Server Alerts** can all be targets from one Monita server connection.

The standard Home Assistant path remains available:

```yaml
action:
  - action: notify.send_message
    target:
      entity_id: notify.security
    data:
      title: "Security"
      message: "Front door opened."
```

Use Home Assistant's entity picker rather than assuming the generated entity ID.

### Push Message

Monita also exposes a dedicated **Push Message** action in Home Assistant. Its compatibility-safe technical action ID remains `monita.send`.

The action editor includes a **Channel** picker. Choose the Monita notification entity for the destination Channel, then set the title, message, priority, Markdown, or advanced extras.

```yaml
action:
  - action: monita.send
    data:
      channel: notify.security
      title: "Security Alert"
      message: "**Front door opened.**"
      priority: 9
      markdown: true
```

When one server exposes several Channels, the Channel target is required. Existing automations that use the older `entry_id` targeting remain supported for compatibility.

### Doorbell and camera image notifications

For a camera entity, use `image_entity`. Home Assistant captures a fresh frame at the moment the action runs. On **Monita 1.1.7+**, a server-centric client-token connection can send that image directly into a selected **Chat Channel**, where it appears as a normal inline Chat photo. Legacy application-token entries continue to use the staged-attachment workflow before sending the message.

**When to use it:** choose `image_entity` for doorbells and Home Assistant-managed cameras/images. It is the preferred workflow because Home Assistant performs the capture directly; the phone never needs a camera URL, Home Assistant login, or LAN access.

```yaml
action:
  - action: monita.send
    data:
      title: "Front Door"
      message: "Someone is at the door."
      priority: 8
      image_entity: camera.front_door
```

The phone never needs access to the Home Assistant camera URL. Home Assistant sends the image bytes to Monita, and Monita serves the authenticated attachment to the Web UI and Monita for Android. For Chat Channels on Monita 1.1.7+, the photo is stored directly on the Chat message and appears inline in the conversation; compatible Android clients can also show the first attached photo as a Big Picture notification preview for unprotected Chats.

Home Assistant `image.*` entities use the same `image_entity` field:

```yaml
action:
  - action: monita.send
    data:
      title: "Latest Snapshot"
      message: "A new snapshot is available."
      image_entity: image.latest_snapshot
```

For an advanced HTTP/HTTPS source, first open Monita Configure → Native bridge security and approve the exact source hostname. Image URLs are disabled until a host is approved. Redirects, loopback and metadata targets are rejected. For trusted private cameras, approve the exact LAN hostname or address. Use `image_url` after authorization. Use this only when the image already exists at a URL that Home Assistant itself can retrieve; `image_entity` is preferred for Home Assistant camera/image entities:

```yaml
action:
  - action: monita.send
    data:
      title: "Driveway"
      message: "Motion detected."
      priority: 7
      image_url: "https://camera.example.com/current.jpg"
```

The integration downloads the URL inside Home Assistant, validates that the response is a supported image, enforces a 25 MiB maximum, and uploads the bytes to Monita. JPEG, PNG, GIF, and WebP are supported. The original URL is not forwarded to the phone or written into legacy protocol extras. `image_entity` and `image_url` are mutually exclusive.

For the complete image lifecycle, security behavior, failure semantics, use cases, and compatibility requirements, see [Image notifications](docs/FEATURES.md#5-image-notifications).

If image capture, download, validation, or upload fails, the action fails clearly instead of silently sending a text-only notification. A message-send failure after successful staging leaves the normal temporary server-side orphan for Monita to expire; the integration does not attempt destructive cleanup.

## Inbound / two-way messages

When **Enable inbound messages** is on, the integration maintains one Monita WebSocket connection for the server. Messages are filtered to the Channels selected in **Manage Channels**.

Each incoming message from a selected Channel updates the integration's **Messages** event entity with:

- message ID
- Channel ID
- Channel name
- title
- message body
- priority
- date
- sender user ID
- sender name
- protocol extras

The integration also creates an **Inbound connection** binary sensor. Its attributes expose reconnect count and the most recent stream error.

Messages sent by the same Home Assistant config entry are tagged and ignored by that entry's inbound stream, preventing an immediate send → receive automation loop.

### Safety behavior

Inbound Monita messages are **events only**. The integration never interprets message text as a Home Assistant command and never executes services automatically. If you want a Chat Channel message to perform an action, create an explicit Home Assistant automation with the conditions and permissions appropriate for that action.

## Credential validation

New server-centric connections validate the client token against Monita's current-user endpoint and then retrieve the accessible Channel list from `GET /application`.

Monita returns Channel role information with that list. Home Assistant uses it to distinguish push-capable Channels from read-only Channels.

Legacy application-token entries continue using the application identity endpoint and safe legacy-compatible fallback introduced in earlier releases.

## Reauthentication and reconfiguration

If Monita rejects a stored token, Home Assistant starts a reauthentication flow instead of requiring the integration to be deleted and recreated.

**Reconfigure** allows a server-centric entry to change the server URL, TLS validation, or replace its client token. **Manage Channels** controls the Channel list independently. Legacy per-Channel entries retain their older reconfiguration behavior.

The integration options expose the native pairing state as **Paired** or **Not paired**. A native pairing can be repaired with a new Monita pairing code or removed independently without deleting the normal notification integration.

Removing a native pairing first revokes the shared bridge credential on Monita. A force-local-remove recovery option is available when the remote server is unavailable or the remote pairing has already been replaced; use it only when the Monita side will be cleaned up separately.

A paired entry also exposes a **Native bridge** connectivity binary sensor. Its attributes include bridge status, repair-required state, queued events, retry count, dropped-event count, last sent/received timestamps, and the last delivery error. Transient outbound failures use bounded exponential retry before an event is counted as dropped.

### Home Assistant Repairs

If Monita rejects the stored native bridge credential, the integration creates an actionable **Repairs** issue in Home Assistant. The issue directs the user to repair native pairing with a new one-time Monita pairing code. The repair issue is cleared automatically after the bridge successfully reconnects, after a successful re-pair, when native pairing is removed, or when the integration entry itself is removed.

## Security

- Tokens are stored in Home Assistant config-entry storage, not `configuration.yaml`.
- Diagnostics redact application tokens, client tokens, the native shared secret, and private webhook identifiers/URLs.
- The application token is never included in the config-entry unique ID.
- Current Monita servers return application identity with the token field removed.
- Use HTTPS when the Monita server is reached over an untrusted network.
- Disable TLS verification only when you intentionally trust the target server/network.
- Inbound messages never execute Home Assistant actions on their own.
- Native webhook requests require the exact shared Bearer secret and only fire Home Assistant events.
- The one-time Monita pairing code is never persisted by Home Assistant.

## Compatibility

For server-centric connections, Push Message uses Monita's legacy-compatible message endpoint with the client token and the selected Channel ID:

```text
POST /message
X-Monita-Key: <client-token>

{
  "appid": <selected-channel-id>,
  "message": "..."
}
```

Image notifications additionally use Monita's staged attachment endpoint:

```text
POST /application/current/attachment
X-Monita-Key: <application-token>
Content-Type: multipart/form-data
```

The returned staged attachment ID is supplied to `POST /message` as `attachmentIds`. The integration does not invent public media URLs or manually build `monita::display.images` / `client::notification.bigImageUrl`; Monita owns that canonical contract.

Monita-specific capabilities are additive. Text-only outbound operation remains compatible with older servers that do not expose the Monita identity or staged attachment endpoints.

## Development

The repository includes:

- Python compile and JSON validation
- Ruff linting
- Hassfest validation
- Home Assistant config-flow and native-pairing tests
- Runtime regression tests for notification delivery, service actions, inbound streaming, event entities, and connection sensors
- Home Assistant Repairs regression coverage
- Locked branding integrity validation

See [CHANGELOG.md](CHANGELOG.md) for release history.

### 1.0 release

Monita for Home Assistant 1.0 is the stable integration baseline for Monita 1.0. The native pairing contract is versioned and validated together with the server release, while the existing application-token notification and optional client-token inbound-message paths remain supported.

## License

MIT

## Branding

**Monita for Home Assistant** is the active product identity.

The exact SVG files supplied on **2026-10-01** are the authoritative artwork:

- [`branding/MonitaHomeAssistant_Full-01.svg`](branding/MonitaHomeAssistant_Full-01.svg) — full Monita for Home Assistant logo
- [`branding/Monita_HA_Icon-01.svg`](branding/Monita_HA_Icon-01.svg) — Monita for Home Assistant icon

Home Assistant and HACS require PNGs on several surfaces, so those raster files are generated directly from the supplied SVG masters. No alternate palette, redraw, trace, simplification, recolor, crop, stretch, or silently regenerated substitute is authoritative.

Branding changes require explicit replacement of the canonical SVG masters and a corresponding branding-lock update.


## Support Gigabyte Grove

If this project is useful to you, you can support ongoing Gigabyte Grove development with an optional [PayPal donation](https://paypal.me/gigabytegrove). Donations are appreciated but never required to use this integration.

## Native bridge security (2.0.3)

A native pairing now subscribes only to explicitly configured outbound event names instead of everything on Home Assistant's event bus. Defaults are `state_changed`, `automation_triggered`, `script_started`. Configure additional exact names under **Monita → Configure → Native bridge security** if existing Monita automations require custom HA events. Sensitive fields, including credentials and location identifiers, are removed from event data. State objects are minimized to entity ID and state. Inbound native events must use the `monita_` prefix and fit within 64 KiB. Normal notifications, camera/image entity attachments, and Monita message streams remain unchanged. Before upgrading an automation relying on custom native events, add its event name to the allowlist immediately afterward.

### Image URL settings without native pairing (2.0.4)

The **Outgoing events and image URL security** option is available for any configured Monita instance, including notification-only setups with no native bridge. Approve the exact hostname or LAN IP serving an `image_url` attachment. `image_entity` camera notifications do not require this option. Changing the policy reloads Monita while retaining its channels, credentials and entity IDs.
