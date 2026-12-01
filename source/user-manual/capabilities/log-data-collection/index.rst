.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Wazuh log data collection gathers logs from endpoints and applications, and relays syslog from network devices, so you can detect threats, investigate incidents, meet compliance requirements, and troubleshoot errors.

.. _manual_log_analysis:

Log data collection
===================

Log data collection gathers logs from your endpoints and applications, so you can detect threats, investigate incidents, meet compliance requirements, and troubleshoot errors. The Wazuh agent reads log files, Windows event channels, macOS unified logs, and command output, and forwards them to the Wazuh manager. For network devices such as firewalls and routers, a Linux endpoint with a Wazuh agent relays their syslog.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      how-it-works
      configuring-log-collection/index
      log-data-analysis
      use-cases
