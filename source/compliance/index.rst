.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Learn how Wazuh helps you meet PCI DSS, GDPR, HIPAA, NIST 800-53, NIST 800-171, TSC, NIS2, FedRAMP, ISO 27001, and CMMC compliance requirements.

Regulatory compliance
=====================

Wazuh helps you meet regulatory compliance requirements. It monitors your endpoints and maps what it detects to the controls of each framework. Wazuh capabilities such as log analysis, file integrity monitoring, configuration assessment, vulnerability detection, and active response support these controls.

The default Wazuh ruleset maps detection rules to PCI DSS, GDPR, HIPAA, NIST 800-53, NIST 800-171, TSC, CMMC, FedRAMP, ISO 27001, and NIS2. To view a framework on the Wazuh dashboard, go to **Security operations** > **Regulatory Compliance**. Each framework has a **Dashboard**, a **Controls**, and a **Findings** tab.

You can also track a compliance standard of your own by adding a compliance identifier to a detection rule. See :ref:`Compliance <data_analysis_rules_compliance>` for the supported keys.

.. note::

   The rule and control mappings in this section are indicative. They show how Wazuh capabilities support the technical controls of each framework. Formal compliance also depends on your organization's policies, procedures, and evidence, and an independent assessor or auditor confirms it.

The following guides explain how Wazuh supports each framework:

-  :doc:`PCI DSS </compliance/pci-dss/index>`: protects cardholder data for organizations that process card payments
-  :doc:`GDPR </compliance/gdpr/index>`: protects the personal data of European Union citizens
-  :doc:`HIPAA </compliance/hipaa/index>`: safeguards electronic protected health information
-  :doc:`NIST 800-53 </compliance/nist/index>`: sets security and privacy controls for information systems and organizations
-  :doc:`NIST 800-171 </compliance/nist-800-171/index>`: protects controlled unclassified information (CUI) that nonfederal organizations handle for the U.S. federal government
-  :doc:`TSC </compliance/tsc/index>`: defines the AICPA Trust Services Criteria used in SOC 2 reports
-  :doc:`NIS2 </compliance/nis2/index>`: sets a common cybersecurity level for essential entities in the European Union
-  :doc:`FedRAMP </compliance/fedramp/index>`: standardizes the security assessment and authorization of cloud services that U.S. federal agencies use
-  :doc:`ISO 27001 </compliance/iso-27001/index>`: defines the requirements for an information security management system (ISMS)
-  :doc:`CMMC </compliance/cmmc/index>`: verifies that U.S. Department of Defense contractors protect federal contract information (FCI) and CUI

.. toctree::
   :hidden:
   :maxdepth: 1

   PCI DSS compliance <pci-dss/index>
   GDPR compliance <gdpr/index>
   HIPAA compliance <hipaa/index>
   NIST 800-53 compliance <nist/index>
   NIST 800-171 compliance <nist-800-171/index>
   TSC compliance <tsc/index>
   NIS2 compliance <nis2/index>
   FedRAMP compliance <fedramp/index>
   ISO 27001 compliance <iso-27001/index>
   CMMC compliance <cmmc/index>
