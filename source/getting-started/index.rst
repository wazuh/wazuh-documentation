.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Get started with Wazuh. Learn about our open source community of developers, the Wazuh components, architecture, and deployment.
  
Getting started with Wazuh
==========================

Wazuh is a free and open source security platform that unifies XDR (Extended Detection and Response) and SIEM (Security Information and Event Management) capabilities. It protects workloads across on-premises, virtualized, containerized, and cloud environments. Wazuh helps individuals and organizations of all sizes protect their data assets against security threats. Organizations worldwide use the platform, from small businesses to large enterprises.

Wazuh components are licensed under the `GNU General Public License, version 2 <https://www.gnu.org/licenses/old-licenses/gpl-2.0.en.html>`__ (GPLv2), the `GNU Affero General Public License, version 3 <https://www.gnu.org/licenses/agpl-3.0.en.html>`__ (AGPLv3), and the `Apache License, Version 2.0 <https://www.apache.org/licenses/LICENSE-2.0>`__ (ALv2).

This guide provides an overview of the Wazuh platform, including its :doc:`components <components/index>`, :doc:`architecture <architecture>`, and common :doc:`use cases <use-cases/index>`.

Community and support
---------------------

Wazuh has one of the largest open source security communities in the world. You can become part of it to learn from other users, participate in discussions, talk to our development team, and contribute to the project. The following resources are available:

-  `Slack channel <https://wazuh.com/community/join-us-on-slack>`__: Join our community channel to chat with our developers and technical team in a close to real-time experience.
-  `Google group <https://groups.google.com/forum/#!forum/wazuh>`__: Here you can share questions and learn from other Wazuh users. It is easy to subscribe via email.
-  `GitHub repositories <https://github.com/wazuh>`__: Get access to the Wazuh source code, report issues, and contribute to the project. We happily review and accept pull requests.
-  `Discord <https://discord.gg/75JBUfKSEW>`__: Engage with our community in dynamic discussions and collaborations on the latest security trends and Wazuh developments.
-  `Reddit <https://www.reddit.com/r/Wazuh/>`__: Join our subreddit to share insights, ask questions, and discuss security issues with fellow users.
-  `X <https://x.com/wazuh>`__: Follow us on X for real-time updates, news, and quick tips from our development team and security experts.
-  `LinkedIn <https://www.linkedin.com/company/wazuh>`__: Stay updated with our professional network and industry news by connecting with us on LinkedIn.
-  `YouTube <https://www.youtube.com/channel/UC3Kr7V99AXOOOuPy4bLhS8w>`__: Subscribe to our YouTube channel for video tutorials, webinars, and walkthroughs of Wazuh features and configurations.

In addition, we provide `professional support, training, and consulting services <https://wazuh.com/professional-services/>`__.

How to install Wazuh
--------------------

Wazuh consists of three :doc:`central platform components <components/index>` and a single universal :doc:`agent <components/wazuh-agent>`.

Install Wazuh on your own infrastructure with one of the following options:

-  The :doc:`Quickstart </quickstart>` uses the :doc:`Wazuh installation assistant </user-manual/reference/installation-utilities/installation-assistant>` to install all the central components on one endpoint in just a few minutes.
-  The :doc:`Installation guide </installation-guide/index>` shows how to install each central component on one or more endpoints and how to deploy Wazuh agents.

Wazuh Console
-------------

`Wazuh Console <https://console.cloud.wazuh.com/login>`__ is the web portal where you manage Wazuh services. It provides access to the following services:

-  :doc:`Wazuh Cloud </cloud-service/wazuh-cloud>`: The software as a service (SaaS) version of Wazuh. The Wazuh team hosts and operates the central components for you. You can start with a `14-day free trial <https://console.cloud.wazuh.com/signup>`__.
-  :doc:`Wazuh CTI </wazuh-cti/index>`: The Wazuh Cyber Threat Intelligence service, which provides detection content, indicators of compromise (IoCs), and vulnerability intelligence that your deployment synchronizes.

For more information, see the :doc:`Wazuh Console documentation </cloud-service/index>`.

Building with AI and LLMs
-------------------------

You can use large language models (LLMs) to help you build, manage, and troubleshoot your Wazuh deployment. To help AI tools give accurate answers, Wazuh provides the documentation in formats that these tools read easily.

Markdown version of each page
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Every page of the Wazuh documentation has a plain text Markdown version. To get it, replace ``.html`` with ``.md`` in the page URL.

For example:

-  **HTML page**: https://documentation.wazuh.com/current/quickstart.html
-  **Markdown version**: https://documentation.wazuh.com/current/quickstart.md

Use the Markdown version when you work with LLMs because it offers:

-  **Cleaner content**: The full page text, without menus or extra formatting.
-  **Full visibility**: Content hidden behind tabs or expandable sections on the web page appears in full.
-  **Clear structure**: Headings, lists, and code blocks keep the page structure, so AI tools read it correctly.
-  **Easy sharing**: You can paste entire guides into an LLM without losing structure or meaning.

Start with the Markdown versions of these pages:

-  `Quickstart <https://documentation.wazuh.com/current/quickstart.md>`__
-  `User manual <https://documentation.wazuh.com/current/user-manual/index.md>`__

Guidance file for AI tools and agents
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh hosts an ``/llms.txt`` file that tells AI tools and agents how to find and use the Wazuh documentation. By default, it directs them to the latest documentation, in the ``/current/`` path. To work with another version, name that version in your request to the AI tool.

The file is at https://documentation.wazuh.com/llms.txt.

Screenshots of Wazuh dashboards
-------------------------------

The following screenshots show dashboards of some of the Wazuh capabilities, including threat hunting, file integrity monitoring, security configuration assessment, vulnerability detection, regulatory compliance, IT hygiene, and others.

.. list-table::
   :width: 100%
   :widths: 50 50

   * - .. thumbnail:: ../images/getting-started/dashboard-overview.png
          :title: Dashboard overview
          :alt: Dashboard overview
     - .. thumbnail:: ../images/getting-started/it-hygiene-dashboard.png
          :title: IT hygiene
          :alt: IT hygiene
   * - .. thumbnail:: ../images/getting-started/configuration-assessment-dashboard.png
          :title: Security configuration assessment
          :alt: Security configuration assessment
     - .. thumbnail:: ../images/getting-started/vulnerability-detection-dashboard.png
          :title: Vulnerability detection
          :alt: Vulnerability detection
   * - .. thumbnail:: ../images/getting-started/threat-hunting-dashboard.png
          :title: Threat hunting
          :alt: Threat hunting
     - .. thumbnail:: ../images/getting-started/fim-dashboard.png
          :title: File integrity monitoring
          :alt: File integrity monitoring
   * - .. thumbnail:: ../images/getting-started/cti-explorer-dashboard.png
          :title: CTI Explorer
          :alt: CTI Explorer
     - .. thumbnail:: ../images/getting-started/cti-explorer-iocs-dashboard.png
          :title: CTI Explorer - IOCs
          :alt: CTI Explorer - IOCs
   * - .. thumbnail:: ../images/getting-started/regulatory-compliance-hipaa.png
          :title: Regulatory compliance - HIPAA
          :alt: Regulatory compliance - HIPAA
     - .. thumbnail:: ../images/getting-started/regulatory-compliance-cmmc.png
          :title: Regulatory compliance - CMMC
          :alt: Regulatory compliance - CMMC
   * - .. thumbnail:: ../images/getting-started/case-management-dashboard.png
          :title: Case management
          :alt: Case management
     - .. thumbnail:: ../images/getting-started/case-management-cases.png
          :title: Case management - Cases
          :alt: Case management - Cases
   * - .. thumbnail:: ../images/getting-started/mitre-attack-dashboard.png
          :title: MITRE ATT&CK
          :alt: MITRE ATT&CK
     - .. thumbnail:: ../images/getting-started/incident-response-dashboard.png
          :title: Incident response
          :alt: Incident response
   * - .. thumbnail:: ../images/getting-started/docker-dashboard.png
          :title: Docker
          :alt: Docker
     - .. thumbnail:: ../images/getting-started/office-365-dashboard.png
          :title: Office 365
          :alt: Office 365

.. toctree::
   :hidden:

   components/index
   architecture
   use-cases/index
