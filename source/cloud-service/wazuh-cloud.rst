.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh Cloud is the software as a service (SaaS) edition of Wazuh. Learn about its benefits and the shared responsibility model.

Wazuh Cloud
===========

Wazuh Cloud is the software as a service (SaaS) edition of Wazuh. We host and run the Wazuh central components for you. You enroll Wazuh agents on your endpoints and use the Wazuh dashboard to monitor them and respond to threats.

If you prefer to run the Wazuh central components yourself, you can install them on premises or in a cloud account you control.

Wazuh Cloud benefits
--------------------

You start without provisioning hardware or installing the Wazuh central components, and we keep them updated and monitored.

As your requirements grow, you can increase the capacity of your environment from Wazuh Console. You also have access to Wazuh technical support.

Paid environments get a weekly report from the Wazuh AI Analyst, which sums up your security posture and recommends actions. Each Wazuh Cloud environment also includes a Professional Feed seat with access to Wazuh Cyber Threat Intelligence (CTI) content.

For security and regulatory compliance, Wazuh Cloud benefits from security hardening and regular security updates. It supports compliance efforts for standards such as PCI DSS and SOC 2.

Shared responsibility model
---------------------------

With Wazuh Cloud, we run the platform and you run security operations on it.

Managed by Wazuh
^^^^^^^^^^^^^^^^

Wazuh handles the hosting, deployment, and maintenance of Wazuh central components. We also handle infrastructure monitoring, scaling, and high availability, the security of the underlying platform, and service updates and version upgrades.

Managed by customer
^^^^^^^^^^^^^^^^^^^

You deploy and configure Wazuh agents on your endpoints, and define custom detection rules, alerting policies, and integrations. You manage access to Wazuh Console and to the Wazuh dashboard for your users. Your team also monitors alerts, investigates security events, and responds to incidents detected in your environment.

.. toctree::
   :hidden:
   :maxdepth: 1

   /cloud-service/getting-started/start-trial
   /cloud-service/getting-started/access-wazuh-wui
   /cloud-service/getting-started/enroll-agents
   /cloud-service/getting-started/starting-faq
   /cloud-service/your-environment/index
   /cloud-service/ai-analyst
   /cloud-service/archive-data/index
