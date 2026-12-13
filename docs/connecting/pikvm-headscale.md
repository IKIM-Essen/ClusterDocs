# PiKVM access through RCC Headscale

Use **RCC Headscale** for approved remote access to a registered laboratory
PiKVM controller. Access is assigned to named administrators and approved
devices; it does not provide general access to RCC or the laboratory network.

Headscale replaces the hosted Tailscale control plane for this workflow.
PiKVM devices and approved administrator computers still use a
Tailscale-compatible client. The client connects to RCC Headscale instead of
creating or joining a personal hosted Tailscale network. No personal Tailscale
SaaS account is part of the RCC design.

## How the connection works

The service creates an encrypted device-to-device connection. It first attempts
a direct connection. When firewalls or NAT prevent direct communication, an
RCC-operated relay carries the already encrypted traffic.

Reviewed policy permits named administrator devices to reach registered PiKVM
controllers only on the management services required for their approved
purpose. The relay does not provide general RCC or Lab-network access.

## Connect to your approved controller

1. Ask RCC operations for access to the specific laboratory controller.
2. Install the supported Tailscale-compatible client when instructed.
3. Complete the one-time enrollment delivered through the approved
   institutional channel.
4. Open the stable PiKVM name supplied with the approval.
5. Remove the local enrollment material after the device has joined.

The Headscale endpoint is a machine-protocol service, not the PiKVM user
interface. Use the supported endpoint and controller name supplied with your
approval; do not copy enrollment details from another installation.

## Safety rules

- Never copy enrollment keys into chat, email, Git, tickets, or shared notes.
- Do not reuse another person's enrolled workstation.
- Do not enroll personal or unapproved devices.
- Do not share PiKVM names or credentials outside the approved team.
- Keep PiKVM authentication enabled inside the tunnel.
- Report a lost computer or unexpected device immediately so RCC can remove
  its access.

## If access fails or a device is lost

Check that the supported client is connected to RCC Headscale and that you are
using the controller name supplied for your approval. If the controller is
unavailable, contact RCC with the device and sanitized error. Do not change
network routes, disable PiKVM authentication, or try another person's enrolled
computer to work around a refusal.

Report a lost or untrusted computer immediately so RCC can revoke its access.
Keep enrollment material and controller credentials out of support messages.
