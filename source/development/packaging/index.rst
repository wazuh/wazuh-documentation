.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Generate the Wazuh virtual machine and the Wazuh manager, indexer, dashboard, and agent packages.

Package generation
==================

Most package scripts build their component inside Docker, so the host needs Docker and the tools each section lists. Run those build commands as a user that can run Docker. The local OVA builder uses VirtualBox and Vagrant, and the macOS agent builds on a macOS host.

.. topic:: Contents

   .. toctree::
      :maxdepth: 2

      generate-ova
      generate-server-package
      generate-indexer-package
      generate-dashboard-package
      generate-agent-package
