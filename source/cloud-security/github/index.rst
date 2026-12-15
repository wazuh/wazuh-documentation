.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how to collect GitHub organization audit logs with the Wazuh module for GitHub and view the findings on the Wazuh dashboard.

Monitoring GitHub
=================

Use Wazuh to monitor the audit log of your GitHub organization. Wazuh shows who changed what, and when, on the Wazuh dashboard. You need a GitHub organization with a GitHub Enterprise Cloud subscription and a Wazuh agent that can reach the GitHub API.

Wazuh monitors the following GitHub activities:

-  Access to your organization or repository settings.
-  Changes in repository permissions.
-  User addition or removal in an organization, repository, or team.
-  Changes in a member’s privilege.
-  Changes to permissions of a GitHub app.
-  Git events such as cloning, fetching, and pushing. Wazuh indexes these events. To generate findings from them, create custom rules.

.. topic:: Contents

   .. toctree::
     :maxdepth: 2

     monitoring-github-activity