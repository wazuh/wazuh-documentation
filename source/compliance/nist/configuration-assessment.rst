.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: The SCA module performs scans to determine if monitored endpoints meet secure configuration and hardening policies. Learn more about it in this section.

Security configuration assessment
=================================

The Wazuh Security Configuration Assessment (SCA) module checks the configuration of your endpoints against hardening policies, such as the Center for Internet Security (CIS) benchmarks.

The Wazuh SCA helps to comply with the following NIST 800-53 controls:

-  **SC-7 Boundary protection:** Monitor and control communications at the external and key internal boundaries of your systems.

-  **IA-5 Authenticator management:** Manage passwords, certificates, keys, and other authenticators, and change default credentials before first use.

-  **CM-6 Configuration settings:** Define secure configuration settings for the hardware, software, and firmware in your systems, and keep every component set to those values.

Wazuh includes SCA policies that check authentication, network, and firewall settings, supporting these controls.

Use case
--------

Check the default deny firewall policy
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Wazuh helps meet SC-7 Boundary protection by checking your endpoints against the CIS benchmarks. In this use case, you review CIS Ubuntu Linux 24.04 LTS Benchmark check 35624 (Ensure ufw default deny firewall policy) on an Ubuntu 24.04 endpoint. SCA scans are enabled by default, so you don't need further configuration.

#. Restart the Wazuh agent to trigger a new SCA scan:

   .. code-block:: console

      # systemctl restart wazuh-agent

#. Click the upper-left menu icon (**☰**) and go to **Endpoint security > Configuration Assessment**.

   .. thumbnail:: /images/compliance/nist/select-configuration-assessment.png
      :title: Select Configuration Assessment
      :alt: Select Configuration Assessment
      :align: center
      :width: 80%

#. Click **Explore agent**, then select the Ubuntu 24.04 endpoint.

   .. thumbnail:: /images/compliance/nist/select-the-endpoint.png
      :title: Select the Ubuntu 24.04 endpoint
      :alt: Select the Ubuntu 24.04 endpoint
      :align: center
      :width: 80%

   .. thumbnail:: /images/compliance/nist/sca-endpoint-dashboard.png
      :title: SCA dashboard for the Ubuntu 24.04 endpoint
      :alt: SCA dashboard for the Ubuntu 24.04 endpoint
      :align: center
      :width: 80%

#. Click the **Inventory** tab.

#. Click **Add filter** and add a filter for ``check.id is 35624`` then click **Save**.

   .. thumbnail:: /images/compliance/nist/sca-add-check-id-filter.png
      :title: Add a filter for check ID 35624
      :alt: Add a filter for check ID 35624
      :align: center
      :width: 80%

   .. thumbnail:: /images/compliance/nist/sca-check-35624.png
      :title: SCA check 35624 result
      :alt: SCA check 35624 result
      :align: center
      :width: 80%

   This SCA check returns **Failed** when the endpoint has no default deny firewall policy configured. Each SCA check also shows the rationale, a description, and the remediation. The ``check.compliance.nist_800_53`` field shows SC-7.

   .. thumbnail:: /images/compliance/nist/sca-check-details.png
      :title: SCA check details
      :alt: SCA check details
      :align: center
      :width: 80%
