<!--
SPDX-FileCopyrightText: 2026 Jonas I. Liechti <j-i-l@t4d.ch>

SPDX-License-Identifier: GPL-3.0-or-later
-->

# Container Platform

This is the base container stack: foundational server configuration, Docker Engine, and Traefik with automatic TLS on the shared `proxy` network. It is the starting point for the service-specific stacks.

## Prerequisites

- Ansible installed on your control machine.
- A target Ubuntu server reachable over SSH.
- A domain name with DNS pointing to the server.
- A DNS provider API token for automatic TLS certificate issuance (the example uses Infomaniak).

## Installation

Create `requirements.yml`:

```yaml
---
collections:
  - name: t4d.WebServerSetup
    type: url
    source: https://github.com/t4d-gmbh/WebServerSetup/releases/latest/download/t4d-WebServerSetup.tar.gz
```

Install it:

```bash
ansible-galaxy collection install -r requirements.yml
```

## Playbook

```yaml
# playbook.yml
---
- name: Deploy Container Platform
  hosts: all
  become: true
  vars_files:
    - vault.yml
  vars:
    dancer_user: "dancer"
    dns_provider: "infomaniak"
    email: "admin@myserver.com"

    swapfile_size: "2G"

    traefik:
      version: "3.7.13"

  tasks:
    - name: Apply basic server configuration
      ansible.builtin.include_role:
        name: t4d.WebServerSetup.basic_config

    - name: Install and configure Docker
      ansible.builtin.include_role:
        name: t4d.WebServerSetup.docker

    - name: Create Docker proxy network
      community.docker.docker_network:
        name: proxy
        state: present

    - name: Deploy Traefik
      ansible.builtin.include_role:
        name: t4d.WebServerSetup.traefik
```

## Inventory

```ini
# inventory.ini
[all]
myserver.com ansible_ssh_user=ansible ansible_ssh_private_key_file=~/.ssh/id_ed25519
```

## Vault

```yaml
CERTRESOLVER:
  infomaniak:
    INFOMANIAK_ACCESS_TOKEN: "your-infomaniak-api-token"
    INFOMANIAK_ENDPOINT: "https://api.infomaniak.com"

TRAEFIK_ENV:
  INFOMANIAK_ACCESS_TOKEN: "your-infomaniak-api-token"

HTPASSWD_USERS:
  - name: admin
    pw_hash: "$apr1$XXXXXXXXXXXXXXXXXX"
```

Generate the dashboard password hash with:

```bash
htpasswd -nbB admin
```

## Run

```bash
ansible-playbook playbook.yml -i inventory.ini --ask-vault-pass
```

## What Gets Deployed

- A swap file and tuned kernel parameters.
- Docker Engine and the Docker Compose plugin.
- Traefik on ports 80/443, connected to the external `proxy` network, with automatic TLS via DNS-01.

## Used Roles

- [Basic Configuration](../roles/basic_config/README.md)
- [Docker](../roles/docker/README.md)
- [Traefik](../roles/traefik/README.md)
