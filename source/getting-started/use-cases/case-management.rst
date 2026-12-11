.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Learn how Wazuh case management helps security teams open cases from findings, track investigation status, document evidence, prioritize cases, and review case activity.

Case management
===============

Case management tracks the investigation of security findings from detection to resolution. It gives security teams a shared record of who reviewed each finding, what they found, and what remains open.

Wazuh stores each case with its finding in the Wazuh indexer, so analysts triage and document findings without leaving the Wazuh dashboard. The :ref:`Case Management <wazuh_dashboard_navigating_the_wazuh_dashboard_case_management>` dashboard is under **Security operations** in the Wazuh dashboard menu.

Opening a case from a finding
-----------------------------

The document details of every finding have a **Case** tab, in dashboards such as **Threat Hunting**, **Malware Detection**, and **File Integrity Monitoring**. From this tab, analysts create a case with a title, a status, and a severity. They can also add a description, a priority, a Traffic Light Protocol (TLP) sharing level, and tags.

.. thumbnail:: /images/getting-started/use-cases/case-management/case-tab-create-case.png
   :title: Case tab of a finding's document details with the form to create a case
   :alt: Case tab of a finding's document details with the form to create a case
   :align: center
   :width: 80%

After an analyst saves the case, the **Case** tab of the finding shows the case details and the investigation comments.

.. thumbnail:: /images/getting-started/use-cases/case-management/case-tab-case-details.png
   :title: Case tab of a finding showing the case details and the investigation comments
   :alt: Case tab of a finding showing the case details and the investigation comments
   :align: center
   :width: 80%

Tracking the status of an investigation
---------------------------------------

Each case has a status that reflects the investigation lifecycle. **Active** means the case is open and no one is working on it yet. An analyst changes it to **Acknowledged** while someone works on the investigation, and to **Completed** when no more work is needed. **Audit** keeps a case for review or compliance, and **Error** marks a mistake, such as a false positive. **Deleted** marks a case as removed but keeps it for history.

.. thumbnail:: /images/getting-started/use-cases/case-management/case-status-options.png
   :title: Status options of a case
   :alt: Status options of a case
   :align: center
   :width: 80%

Wazuh records the user who last updated each case, and when the case was created and last updated. These fields give security teams an audit trail of every investigation.

.. thumbnail:: /images/getting-started/use-cases/case-management/case-user-and-timestamps.png
   :title: User, creation time, and last update time of a case
   :alt: User, creation time, and last update time of a case
   :align: center
   :width: 80%

Documenting investigation findings
----------------------------------

Analysts add comments to a case to record evidence, decisions, and next steps. Analysts can edit or delete their own comments. Tags group related cases, for example by campaign, affected asset, or attack technique.

.. thumbnail:: /images/getting-started/use-cases/case-management/case-comments-and-tags.png
   :title: Tags and comments of a case
   :alt: Tags and comments of a case
   :align: center
   :width: 80%

Prioritizing cases
------------------

Severity and priority help security teams decide which cases to handle first. Severity describes the impact of the case, from informational to critical. Priority sets the triage order, from low to urgent. The TLP level, from **TLP:CLEAR** to **TLP:RED**, tells analysts how widely they can share the case information.

.. thumbnail:: /images/getting-started/use-cases/case-management/case-tlp-levels.png
   :title: TLP levels available for a case
   :alt: TLP levels available for a case
   :align: center
   :width: 80%

The **Cases** tab of the **Case Management** dashboard lists the cases across your environment. Analysts filter the list by status, severity, priority, and user to focus on the cases that need attention. The **Cases** and **Dashboard** tabs show the cases of findings in the selected time range, the last 24 hours by default. To see a case opened on an older finding, widen the time range.

.. thumbnail:: /images/getting-started/use-cases/case-management/cases-tab.png
   :title: Cases tab of the Case Management dashboard listing the cases across the environment
   :alt: Cases tab of the Case Management dashboard listing the cases across the environment
   :align: center
   :width: 80%

Reviewing case activity
-----------------------

Security teams need an overview of open and closed investigations to manage their workload. The **Dashboard** tab of the **Case Management** dashboard summarizes case activity across your environment.

.. thumbnail:: /images/getting-started/use-cases/case-management/case-management-dashboard-tab.png
   :title: Dashboard tab of the Case Management dashboard summarizing case activity
   :alt: Dashboard tab of the Case Management dashboard summarizing case activity
   :align: center
   :width: 80%
