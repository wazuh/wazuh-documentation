.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how Wazuh capabilities and modules help you implement and monitor security controls related to NIST SP 800-53.

.. _nist:

Using Wazuh for NIST 800-53 compliance
======================================

NIST Special Publication 800-53, from the National Institute of Standards and Technology, is a catalog of security and privacy controls for information systems. U.S. federal agencies use these controls to protect federal information, and many other organizations use them as a reference.

This document outlines use cases that show how Wazuh helps you meet NIST SP 800-53 controls. Each section names the controls a Wazuh capability supports and shows one or more use cases with step-by-step instructions.

Wazuh rules and Security Configuration Assessment (SCA) policies map findings to NIST SP 800-53 controls. You can also map custom rules to one or more NIST SP 800-53 controls. In Wazuh 5.0, rules use the :doc:`Sigma format </user-manual/data-analysis/rules>`. To map a custom rule to a NIST SP 800-53 control, add the control identifier to the ``nist_800_53`` list under the ``compliance`` field of the rule. For example:

.. code-block:: yaml

   compliance:
     nist_800_53:
       - AC-2
       - IA-5
       - AU-6

Refer to the :doc:`Rules </user-manual/data-analysis/rules>` section for more information. To create a custom rule and put it into production, see :ref:`Create a custom rule <data_analysis_create_custom_rule>`.

.. note::

   These rules and control mappings are indicative and do not by themselves certify compliance. See :doc:`Regulatory compliance </compliance/index>` for more details.

The `Wazuh for NIST 800-53 revision 5 guide (PDF) <https://wazuh.com/resources/Wazuh-NIST-800-53-guide.pdf>`__ explains how Wazuh capabilities help you meet NIST 800-53 controls.

The use cases are in the following sections:

.. toctree::
   :maxdepth: 1

   visualization-and-dashboard
   log-data-analysis
   configuration-assessment
   malware-detection
   file-integrity-monitoring
   system-inventory
   vulnerability-detection
   active-response
   threat-intelligence
