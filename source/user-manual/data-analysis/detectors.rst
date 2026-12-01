.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: A detector runs a set of rules against the events of one integration on a schedule. Each match creates a finding. Learn how to create custom detectors in this section.

.. _data_analysis_detectors:

Detectors
=========

A detector runs a set of rules against the events of one integration on a schedule. Each match creates a finding, which you investigate on the Wazuh dashboard.

Detectors belong to the custom or standard space, and promotion doesn't move them. Wazuh provides the standard detectors, and you create custom detectors to choose your own rules and schedule.

Wazuh provides one standard detector for each standard integration that has rules. Standard detectors have no alerting triggers: they record findings, but they don't raise alerts or call notification channels. You can stop and start a standard detector, but you can't change its other settings or delete it.

.. thumbnail:: /images/manual/data-analysis/ruleset-management-detectors.png
   :title: Detectors
   :alt: Detectors
   :align: center
   :width: 80%

Creating custom detectors
-------------------------

Follow the steps below to create a custom detector:

#. Navigate to **Ruleset Management** > **Detection** > **Detectors** and click **Create detector**.

#. Enter a name for the detector and select a data source.

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-create-detectors-1.png
      :title: Create a detector
      :alt: Create a detector
      :align: center
      :width: 80%

#. In **Data source**, select the ``wazuh-events-v5-<category>`` index that matches the category of the integration, for example ``wazuh-events-v5-system-activity``. Select the **Space** and the **Integration**. The Integration list shows only the integrations in the selected space, so promote your own integration to the custom space first. You can include or exclude the rules the detector covers.

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-create-detectors-2.png
      :title: Configure the detector
      :alt: Configure the detector
      :align: center
      :width: 80%

   In **Detector schedule**, set **Run every** to how often the detector runs, in minutes, hours, or days. The default is every 1 minute.

#. Click **Create detector** to save the detector.

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-create-detectors-3.png
      :title: Detector schedule
      :alt: Detector schedule
      :align: center
      :width: 80%

Disabling or tuning a Standard rule
-----------------------------------

Standard content is read-only because Wazuh continuously syncs it from the CTI feed (see :doc:`Space <space>`), so you cannot edit or disable a Standard rule directly. To stop it from generating findings, exclude it through a detector instead.

To silence a specific Standard rule:

#. Go to **Ruleset Management** > **Detection** > **Rules**, set the space selector to **Standard**, and open the rule you want to silence. Note its **Integration** field. The standard space can have more than one similarly named integration, such as ``windows`` and ``windows-rules``, so confirm you have the right one.

#. Go to **Ruleset Management** > **Detection** > **Detectors**, apply a filter for content in the standard space, and open the detector that covers that integration.

#. From the detector's **Actions** menu, select **Stop detector**.

   .. warning::

      A stopped detector produces no findings, and the events indexed while it's stopped are never evaluated later. Starting it again resumes detection only from that moment, so create the replacement detector right after you stop the original.

#. Back on the **Detectors** page, click **Create detector**.

#. Configure the new detector using the same indices and integration as the one you stopped.

#. In **Selected rules**, choose which rules from standard space you want active, and leave out the rule you want to silence. The **Space** control in this panel selects which space's rules you're browsing to choose from, it does not set where the new detector is saved.

#. Click **Create detector**. Wazuh automatically saves it to the custom space.

Example: Silencing a rule that is generating false positives
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Suppose the standard ``windows`` integration's "Windows event log cleared - {{user.name}}" rule is generating false positives in your environment. You cannot disable it, so you replace the detector that runs it:

#. Go to **Ruleset Management** > **Detection** > **Detectors** and set the space selector to **Standard**. Search and select the ``windows`` detector, then select **Stop detector** from its **Actions** menu.

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-stop-detector.png
      :title: Stop the Standard detector
      :alt: Stop the Standard detector
      :align: center
      :width: 80%

   Note the **Data source** and the **Integration** as they will be used in the next step.

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-detector-details.png
      :title: Detector data source and integration
      :alt: Detector data source and integration
      :align: center
      :width: 80%

#. Click **Create detector** and configure a new detector on the same index and integration. Under **Rules**, set **Space** to **Standard**, because the windows integration is in the standard space. This example uses the following parameters:

   -  Name: windows-Custom
   -  Data source (index): wazuh-events-v5-system-activity
   -  Integration: windows

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-create-detector-windows-custom.png
      :title: Create the windows-Custom detector
      :alt: Create the windows-Custom detector
      :align: center
      :width: 80%

#. In **Selected rules**, keep every rule from Standard space selected and deselect "Windows event log cleared - {{user.name}}".

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-detector-select-rules.png
      :title: Deselect the rule
      :alt: Deselect the rule
      :align: center
      :width: 80%

#. Click **Create detector**.

   The new detector runs in Custom space without that rule, while the original stays intact in Standard space and keeps receiving CTI updates.

   .. thumbnail:: /images/manual/data-analysis/ruleset-management-detector-windows-custom.png
      :title: The windows-Custom detector
      :alt: The windows-Custom detector
      :align: center
      :width: 80%

This separation keeps your customizations safe: only content in standard space updates automatically from CTI, while content in custom space stays unchanged.
