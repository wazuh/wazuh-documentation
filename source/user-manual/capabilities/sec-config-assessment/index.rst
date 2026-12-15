.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
  :description: Find out more about the Wazuh Security Configuration Assessment capability. What is SCA, how it works, how to configure it, create custom policies, and use cases.

.. _manual_sec_config_assessment:

Security Configuration Assessment
=================================

Security Configuration Assessment (SCA) checks your monitored endpoints for misconfigurations, such as weak password settings, unneeded services, or a disabled firewall. Each check reports **Passed**, **Failed**, or **Not applicable**, and a failed check includes remediation guidance.

SCA runs by default on every Wazuh agent, with the policy for the endpoint's operating system. You can see the results under **Endpoint security** > **Configuration Assessment** on the Wazuh dashboard. SCA policies can check the following:

- The existence of files, directories, registry keys, and registry values
- Files inside directories, tested recursively
- Running processes
- The contents of files, command output, and registry value data

The built-in policies are based mostly on the CIS benchmarks. You can also write your own policies or extend the built-in ones.

.. toctree::
   :maxdepth: 2

   how-it-works
   Configuring SCA <how-to-configure>
   available-sca-policies
   use-cases
