.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh helps you meet GDPR technical requirements with file integrity monitoring, log data analysis, configuration assessment, and email alerts.

Using Wazuh for GDPR compliance
===============================

The European Union's General Data Protection Regulation (GDPR) was created to establish a harmonized data privacy framework across Europe. Its primary focus is protecting the data of European Union citizens. The regulation aims to improve user data privacy and change how European Union organizations approach data privacy.

Wazuh supports GDPR compliance through log collection, file integrity monitoring, configuration assessment, intrusion detection, and automated threat response.

.. note::

   These rules and control mappings are indicative and do not by themselves certify compliance. See :doc:`Regulatory compliance </compliance/index>` for more details.

To view the GDPR related data on the Wazuh dashboard:

#. Click the menu icon, then navigate to **Security operations** > **Regulatory Compliance** > **GDPR**.

#. Click **Dashboard** to see an overview, including the top 10 agents, GDPR requirements, and top requirements over time.

   .. thumbnail:: /images/compliance/gdpr/gdpr-dashboard.png
      :title: GDPR Dashboard
      :alt: GDPR Dashboard tab with the top agents by event count and the GDPR requirements charts
      :align: center
      :width: 80%

#. Switch to the **Controls** tab to view the GDPR requirements breakdown. The **Controls** tab groups requirements by chapter, from I to XI, with the articles of each chapter under it. For example, a finding tagged ``II_5.1.f`` appears under Article 5 in chapter II.

   .. thumbnail:: /images/compliance/gdpr/gdpr-controls.png
      :title: GDPR Controls
      :alt: GDPR Controls tab listing GDPR requirements with their finding counts
      :align: center
      :width: 80%

#. Switch to the **Findings** tab to view the findings related to the GDPR requirements. This shows GDPR findings generated within your environment regardless of the log source.

   .. thumbnail:: /images/compliance/gdpr/gdpr-findings.png
      :title: GDPR Findings
      :alt: GDPR Findings tab listing findings mapped to GDPR requirements
      :align: center
      :width: 80%

Wazuh includes default rules and decoders that detect attacks, system errors, security misconfigurations, and policy violations. By default, these rules map to the associated GDPR requirements. In Wazuh 5.0, :doc:`rules </user-manual/data-analysis/rules>` use the Sigma format. You can map a custom rule to one or more GDPR requirements. To do this, add the requirement to the ``gdpr`` list under the ``compliance`` field of the rule. For example, ``II_5.1.f``.

.. code-block:: yaml

   compliance:
     gdpr:
       - II_5.1.f
       - IV_32.1.a
       - IV_33.1

To create a custom rule and put it into production, see :ref:`Create a custom rule <data_analysis_create_custom_rule>`.

The `Wazuh for GDPR white paper (PDF) <https://wazuh.com/resources/Wazuh_GDPR_White_Paper.pdf>`__ explains how Wazuh modules help with GDPR compliance. This document does not cover the formal GDPR requirements, because they fall outside its technical scope.

You can find technical requirements that Wazuh supports in the following sections:

.. toctree::
   :maxdepth: 1

   gdpr-II
   gdpr-III
   gdpr-IV
