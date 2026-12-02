<!--
SPDX-FileCopyrightText: 2026 Jonas I. Liechti <j-i-l@t4d.ch>

SPDX-License-Identifier: GPL-3.0-or-later
-->

# Container Platform + Auth

This stack adds Authentik to the [Container Platform](ContainerPlatform.md). It provides the shared identity layer used to protect services such as OpenCPU.

## Prerequisites

- The same prerequisites as the [Container Platform](ContainerPlatform.md).
- A hostname for Authentik, e.g. `auth.myserver.com`, with a DNS record pointing to the server.
- Install the collection as described in [Container Platform](ContainerPlatform.md#installation).

## Playbook

```yaml
# playbook.yml
---
- name: Deploy Container Platform + Auth
  hosts: all
  become: true
  vars_files:
    - vault.yml
  vars:
    dancer_user: "dancer"
    docker_user: "dancer"
    dns_provider: "infomaniak"
    email: "admin@myserver.com"

    swapfile_size: "2G"

    traefik:
      version: "3.7.13"

    AUTHENTIK_TAG: "2025.6.3"
    AUTHENTIK:
      server_url: "https://auth.myserver.com"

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

    - name: Deploy Authentik
      ansible.builtin.include_role:
        name: t4d.WebServerSetup.authentik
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

AUTHENTIK_ENV:
  POSTGRES_USER: "authentik"
  POSTGRES_PASSWORD: "a-strong-database-password"
  POSTGRES_DB: "authentik"
  AUTHENTIK_SECRET_KEY: "a-long-random-secret-key"
  AUTHENTIK_TAG: "2025.6.3"
```

Generate the Authentik secret with:

```bash
openssl rand -base64 48
```

## What Gets Deployed

- Everything from the Container Platform.
- Authentik server, worker, PostgreSQL, and the automated database backup service.
- Authentik is routed through Traefik and can be used as the identity provider for other services.

## Used Roles

- [Basic Configuration](../roles/basic_config/README.md)
- [Docker](../roles/docker/README.md)
- [Traefik](../roles/traefik/README.md)
- [Authentik](../roles/authentik/README.md)
