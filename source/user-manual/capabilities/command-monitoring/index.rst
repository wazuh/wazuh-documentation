.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
    :description: Explore Wazuh command monitoring: run commands or binaries on monitored endpoints and forward their output for analysis.

.. _manual_command_monitoring:

Command monitoring
==================

Command monitoring runs the commands you configure on monitored endpoints, at the interval you specify, and sends their output to Wazuh. Wazuh stores each command output as an event. To generate findings from the output, you create a detection rule. You can view the resulting findings in the Wazuh dashboard under **Threat intelligence** > **Threat Hunting** > **Findings**.

Use command monitoring to run commands or scripts that do the following:

-  Checks that a critical service or process is running
-  Monitors disk space, memory, or CPU usage thresholds
-  Runs custom security or compliance checks (for example, verifying a configuration setting)
-  Detects the presence or absence of specific files, users, or packages
-  Integrates third-party scripts or health-check tools in Wazuh
-  Periodically checks network connectivity or port-reachability

:doc:`Security Configuration Assessment </user-manual/capabilities/sec-config-assessment/index>` and :doc:`System inventory </user-manual/capabilities/system-inventory/configuration>` also cover some of these checks. Use command monitoring when you need a shorter interval or a check of your own.

.. topic:: Contents

    .. toctree::
        :maxdepth: 2

        how-it-works
        requirements
        configuration
        security-considerations
        use-cases/index