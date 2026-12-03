<!--
SPDX-FileCopyrightText: 2024-2026 Jonas I. Liechti <j-i-l@t4d.ch>

SPDX-License-Identifier: GPL-3.0-or-later
-->

<div align="center">

<img src="https://raw.githubusercontent.com/t4d-gmbh/WebServerSetup/main/_static/logo.svg" alt="WebServerSetup Logo" width="400">

<p>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/stack-container-platform.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/stack-container-platform.yml?label=Container%20Platform" alt="Container Platform">
  </a>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/stack-container-platform-auth.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/stack-container-platform-auth.yml?label=Container%20Platform%20%2B%20Auth" alt="Container Platform + Auth">
  </a>
  <br>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/stack-headscale-vpn.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/stack-headscale-vpn.yml?label=Headscale%20VPN" alt="Headscale VPN">
  </a>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/stack-netbird-vpn.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/stack-netbird-vpn.yml?label=NetBird%20VPN" alt="NetBird VPN">
  </a>
  <br>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/stack-django-webapp.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/stack-django-webapp.yml?label=Django%20Web%20App" alt="Django Web App">
  </a>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/stack-django-update.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/stack-django-update.yml?label=Django%20Update" alt="Django Update">
  </a>
  <br>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/stack-r-analytics.yml">
    <img src="https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/stack-r-analytics.yml?label=R%20Analytics" alt="R Analytics">
  </a>
  <br>
  <a href="https://github.com/t4d-gmbh/WebServerSetup/releases">
    <img src="https://img.shields.io/github/downloads/t4d-gmbh/WebServerSetup/total?label=Downloads" alt="Release downloads">
  </a>

</p>
<h1>Web Server Setup</h1>
<p>Automated Deployments
  <br> IaC-style
</p>
<br><br>
<pre><small>An Ansible Collection provided by</small>
<br>
<a href="https://github.com/t4d-gmbh"><picture><source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/t4d-gmbh/.github/main/static/logo/wb/T4D_deploy.svg"><source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/t4d-gmbh/.github/main/static/logo/bw/T4D_deploy.svg"><img alt="T4D Logo" src="https://raw.githubusercontent.com/t4d-gmbh/.github/main/static/bw/T4D_deploy.svg" width="220" style="vertical-align: middle;"></picture></a>
</pre>
</div>
<!-- README-header -->

This Ansible collection provides a set of roles designed to automate the setup and management of web servers, specifically tailored for deploying Django applications. The collection includes roles for user initialization, server hardening, PostgreSQL setup, SSL certificate management, Nginx configuration, web application installation, Gunicorn setup, and application updates, as well as container management with Docker, Traefik, Authentik, OpenCPU, NetBird, and Headscale.

## Installation

Install the latest release directly from GitHub:

```bash
ansible-galaxy collection install \
  https://github.com/t4d-gmbh/WebServerSetup/releases/latest/download/t4d-WebServerSetup.tar.gz
```

To pin a specific release, replace `<tag>` with the release tag you want (see [Releases](https://github.com/t4d-gmbh/WebServerSetup/releases)):

```bash
ansible-galaxy collection install \
  "https://github.com/t4d-gmbh/WebServerSetup/releases/download/<tag>/t4d-WebServerSetup-<tag>.tar.gz"
```

Or add it to `requirements.yml`:

```yaml
collections:
  - name: https://github.com/t4d-gmbh/WebServerSetup/releases/latest/download/t4d-WebServerSetup.tar.gz
    type: url
```

For development against the latest `main`, install from Git:

```yaml
collections:
  - name: t4d.WebServerSetup
    type: git
    source: https://github.com/t4d-gmbh/WebServerSetup.git
    version: main
```

> **Note:** Use the attached `t4d-WebServerSetup*.tar.gz` release assets. GitHub's automatically generated source archives are not valid Ansible collection artifacts.

## Integration Tests

These stacks verify that roles work together as functional deployments:

*   **Container Platform** ([example playbook](examples/ContainerPlatform.md))
    Base container host: foundational server configuration, Docker Engine, and Traefik with automatic TLS on the shared proxy network, verified with a live HTTP→HTTPS routed backend.
*   **Container Platform + Auth** ([example playbook](examples/ContainerPlatformAuth.md))
    Container Platform plus Authentik with functional readiness, API-token, worker-health, and container-restart checks.
*   **NetBird VPN** ([example playbook](examples/NetBirdVPN.md))
    Self-hosted NetBird zero-trust VPN behind Traefik: combined management/signal/relay/STUN server plus web dashboard with automatic TLS, including the TLS reverse proxy for exposing internal services.
*   **Headscale VPN** ([example playbook](examples/HeadscaleVPN.md))
    Docker + Traefik + Headscale control plane with functional health, admin-auth, and CLI checks; embedded DERP/STUN configuration is tracked in [AGENTS_REPORTS.md](AGENTS_REPORTS.md).
*   **Full Infrastructure (composed example)** ([example playbook](examples/FullInfrastructure.md))
    Container Platform + Auth combined with OpenCPU; demonstrates how the base platform and service stacks compose into a complete deployment.
*   **Django Web App** ([example playbook](examples/DjangoWebApp.md))
    End-to-end deployment of a Django web application: server hardening, PostgreSQL database, SSL certificates via Certbot, Nginx reverse proxy, application installation with Celery task queue and Gunicorn WSGI server.
*   **Django Update** ([example playbook](examples/DjangoWebApp.md))
    Installs a Django application from a Git repository, pushes a new revision, and verifies dependency installation, static collection, migrations, service restarts, and the live HTTP response.
*   **R Analytics** ([example playbook](examples/RAnalytics.md))
    Authenticated R computing environment: OpenCPU server for running R scripts via a REST API, secured behind Authentik and accessible through Traefik.
*   **GitLab CE VPN-only (example)** ([example playbook](examples/GitLab.md))
    GitLab CE reachable only through the NetBird overlay: netbird client enrollment, TLS via certbot DNS-01 (host never publicly reachable), omnibus package install.

## Roles Included

*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-basic_config.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-basic_config.yml) **[Basic Configuration](roles/basic_config/README.md)** ⚙️  
    Manages **foundational server configurations**, primarily focusing on **swap space management** and **kernel parameter tuning** for optimal performance.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-init_ansible.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-init_ansible.yml) **[Init Ansible](roles/init_ansible/README.md)** 👤  
    Sets up a new user for Ansible automation, configures sudo access, sets up SSH keys, and disables password authentication for enhanced security.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-hardenServer.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-hardenServer.yml) **[Harden Server](roles/hardenServer/README.md)** 🔒  
    Hardens an Ubuntu server by implementing security best practices, including configuring the Uncomplicated Firewall (UFW) and securing SSH access.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-postgresqlSetup.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-postgresqlSetup.yml) **[PostgreSQL Setup](roles/postgresqlSetup/README.md)** 🐘  
    Installs and configures PostgreSQL using Docker, ensuring that the necessary packages are installed and a PostgreSQL container is created and running.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-certbot.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-certbot.yml) **[Certbot](roles/certbot/README.md)** 🔑  
    Installs and configures Certbot for obtaining and managing SSL certificates using the Infomaniak DNS plugin, ensuring automatic renewal of certificates.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-nginxWebServer.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-nginxWebServer.yml) **[Nginx Web Server](roles/nginxWebServer/README.md)** 🌍  
    Installs and configures Nginx as a web server for a Django application, managing SSL certificates and serving static files.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-installWebApp.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-installWebApp.yml) **[Install Web App](roles/installWebApp/README.md)** 📦  
    Installs and configures a Django web application, setting up the necessary environment, creating a dedicated user, and managing application secrets.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-gunicornSetup.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-gunicornSetup.yml) **[Gunicorn Setup](roles/gunicornSetup/README.md)** 🚀  
    Sets up Gunicorn as a WSGI server for your web application, configuring it to run as a systemd service.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-buildFrontend.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-buildFrontend.yml) **[Build Frontend](roles/buildFrontend/README.md)** 🎨  
    Installs Node.js and builds frontend assets (Vite, Tailwind CSS) for Django applications, running `npm ci` and the configured build command.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-celerySetup.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-celerySetup.yml) **[Celery Setup](roles/celerySetup/README.md)** 🍃  
    Sets up Celery as a task queue for your web application, configuring RabbitMQ as a message broker and managing Celery as a systemd service.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-updateWebApp.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-updateWebApp.yml) **[Update Web App](roles/updateWebApp/README.md)** 🔄  
    Updates and manages a Django web application by fetching the latest changes from the Git repository, installing dependencies, collecting static files, and applying database migrations.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-docker.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-docker.yml) **[Docker Setup](roles/docker/README.md)** 🐳  
    Installs Docker and Docker Compose, configures the Docker service, and adds the specified user to the Docker group for container management.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-headscale.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-headscale.yml) **[Headscale](roles/headscale/README.md)** 🛠️  
    Installs and configures Headscale, a self-hosted implementation of Tailscale, including setting up necessary directories, configuration files, and starting the Headscale container.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-netbird.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-netbird.yml) **[NetBird](roles/netbird/README.md)** 🕸️  
    Installs and configures a self-hosted NetBird platform: the combined management, signal, relay, and STUN server plus the web dashboard as Docker containers, integrated with Traefik for TLS and routing, with optional reverse-proxy support for exposing internal services.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-netbird_client.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-netbird_client.yml) **[NetBird Client](roles/netbird_client/README.md)** 🕷️  
    Installs the NetBird client from the official apt repository and enrolls the host into a self-hosted (or cloud) NetBird network using a setup key.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-gitlab.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-gitlab.yml) **[GitLab](roles/gitlab/README.md)** 🦊  
    Installs GitLab CE from the official omnibus apt repository with a fully managed gitlab.rb, using certbot DNS-01 certificates for TLS so the server can run VPN-only (unreachable from the public internet).
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-traefik.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-traefik.yml) **[Traefik](roles/traefik/README.md)** 🚦  
    Installs and configures Traefik as a reverse proxy and load balancer, managing routing for services and providing SSL termination with Let's Encrypt.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-authentik.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-authentik.yml) **[Authentik](roles/authentik/README.md)** 🛂  
    Installs and configures Authentik in a docker container and provides the necessary configuration for Traefik to include the service into the reverse proxy.
*   [![build](https://img.shields.io/github/actions/workflow/status/t4d-gmbh/WebServerSetup/molecule-opencpu.yml?label=build)](https://github.com/t4d-gmbh/WebServerSetup/actions/workflows/molecule-opencpu.yml) **[OpenCPU](roles/opencpu/README.md)** 📊  
    Installs and configures OpenCPU as a Docker container with Traefik integration and optional Authentik authentication.

## Usage Examples
You find more complete usage examples under `examples/`. Install the collection as described in [Installation](#installation) before running them.

### Initial Setup
This assumes a vanilla Ubuntu instance on which the user `ansible` will be set up and will get access with an SSH key that you must provide with the `public_key_path` argument.

The playbook could look as follows:
```yaml
# prepare.yml
---
- name: Initialize Ansible user
  hosts: all
  become: yes
  vars:
    public_key: "{{ lookup('file', public_key_path) }}"
    new_ansible_user: ansible # Set your desired username here
  tasks:
    - name: Include the example role
      become: yes
      ansible.builtin.import_role:
        name: t4d.WebServerSetup.init_ansible
```

To run it:
`ansible-playbook prepare.yml -e "public_key_path=/path/to/your/public_key.pub" -e "ansible_user=ubuntu" -e "ansible_ssh_private_key_file=/path/to/your/ssh/file" -e "public_key_path=/path/to/the/used/sshkey" -i your_inventory_file`

### Django Webapplication
It is recommended to run the Initial Setup before configuring the server.

#### Server configuration
This playbook will completely set up the Web application. For this to work you must:
*   Set the Ansible user and SSH key in *your_inventory_file*;
*   Have the following variables set in a local `vault.yml` file: `vault_db_password` (the password for the PostgreSQL database), `vault_infomaniak_DNS_key` (an Infomaniak token to perform DNS challenges), and `vault_repository_token` (an HTTP token that allows read access to your Django web app);
*   Have your Django application set up to use `python-decouple` and take the following variables from the `.env` file: `DATABASE_NAME`, `DATABASE_USER`, `DATABASE_PASSWORD`, `SECRET_KEY`, `ALLOWED_HOSTS`, `STATIC_ROOT`, `MEDIA_ROOT`.

The setup playbook can then look as follows:
```yaml
# setup.yml
---
- name: Configure Django Web App
  hosts: all # or target a specific host
  vars_files:
    - vault.yml # Include the vault file
  vars:
    app_name: myDjangoApp # Name of your Django application
    db_name: my_django_db # Name of the PostgreSQL database
    db_user: my_django_user # PostgreSQL user for the database
    # certbot & nginx specific setup
    server_name: myAwesomeSite.com # Your server's domain name or IP
    domain_name: myAwesomeSite.com # Domain name for the SSL certificate
    certbot_email: some@e.mail # Email for Certbot notifications
    # you likely don't want to change this
    cert_path: /etc/letsencrypt/live/{{ domain_name | lower }}/fullchain.pem
    key_path: /etc/letsencrypt/live/{{ domain_name | lower }}/privkey.pem
    # to get the web app
    git_remote: gitlab.com # or github.com or whatever
    git_repository_path: "<user>/<myapp>.git" # Git repository URL
    git_repository_branch: main # branch or tag
    # gunicorn setup
    gunicorn_workers: 3 # Number of Gunicorn workers
  roles:
    - t4d.WebServerSetup.basic_config # Added the basic_config role here
    - t4d.WebServerSetup.hardenServer
    - t4d.WebServerSetup.postgresqlSetup
    - t4d.WebServerSetup.certbot
    - t4d.WebServerSetup.nginxWebServer
    - t4d.WebServerSetup.installWebApp
    - t4d.WebServerSetup.celerySetup
    - t4d.WebServerSetup.gunicornSetup
```

To run it:
`ansible-playbook setup.yml --ask-vault-pass -i your_inventory_file`

#### Update Webapplication
This playbook assumes a fully configured web server on which it updates the Django application.
```yaml
---
- name: Update Django Web Application
  hosts: all # or target the specific host
  vars_files:
    - vault.yml # Include the vault file
  vars:
    app_name: myDjangoApp # Name of your Django application
    # to get the web app
    git_remote: gitlab.com # or github.com or whatever
    git_repository_path: "<user>/<myapp>.git" # Git repository URL
    git_repository_branch: main # branch or tag
  roles:
    - t4d.WebServerSetup.updateWebApp
```
