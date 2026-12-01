.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: A space is a storage location for detection content: integrations, decoders, KVDBs, filters, and rules. Learn about the draft, test, custom, and standard spaces in this section.

.. _data_analysis_space:

Space
=====

A space is a storage location for detection content: integrations, decoders, KVDBs, filters, and rules. Spaces let you build and test your own content apart from the content Wazuh ships. Wazuh provides four spaces: draft, test, custom, and standard.

+--------------+------------------------------------------------------------------------+
| Space        | Description                                                            |
+==============+========================================================================+
| **Draft**    | A writable space for user-generated content where users can create,    |
|              | read, update, and delete resources.                                    |
+--------------+------------------------------------------------------------------------+
| **Test**     | Read-only. Receives content promoted from draft. Used for log test     |
|              | operations and content validation before final promotion.              |
+--------------+------------------------------------------------------------------------+
| **Custom**   | Read-only. The final space for user content. Content promoted to this  |
|              | space is used by the Wazuh data analysis capability to actively decode |
|              | and process logs.                                                      |
+--------------+------------------------------------------------------------------------+
| **Standard** | Read-only content synced from the CTI API. This is the baseline        |
|              | detection content.                                                     |
+--------------+------------------------------------------------------------------------+

The draft, test, and custom spaces hold your custom content, but you create and edit content only in the draft space. The test and custom spaces are read-only: their content changes only when you promote content into them, as described in the promotion workflow below.

The standard space holds the content Wazuh ships and updates from CTI. The custom space holds the content you promote. Each space runs its own policy, so CTI updates change only the standard space.

.. note::

   Content in the standard space is read-only, so you cannot disable or edit a standard rule directly. To turn off or replace a standard rule's findings, create a detector that excludes that rule (see :ref:`Detectors <data_analysis_detectors>`), or promote a copy of the rule through draft → test → custom if you need to change its logic.

.. thumbnail:: /images/manual/data-analysis/ruleset-management-spaces.png
   :title: Ruleset Management spaces
   :alt: Ruleset Management spaces
   :align: center
   :width: 80%

.. _data_analysis_promotion_workflow:

Promotion workflow
------------------

Promotion moves your content from the draft space to the test space, and then to the custom space, so you can validate changes before they reach production.

-  **Draft → Test**: Content is promoted to the test space for validation and functional testing using the Wazuh Log test tool. Log test checks the decoders, KVDBs, and rules defined in the test, custom, and standard spaces.

-  **Test → Custom**: After successful validation, content is promoted to the custom space, where it becomes active in production. The Wazuh data analysis capability then uses the promoted content to decode, normalize, and analyze incoming events.

.. _data_analysis_removing_promoted_content:

Removing promoted content
-------------------------

The test and custom spaces are read-only, so you can't delete content from them directly. Each promotion also removes from the target space anything that's no longer in the source space, so you remove promoted content through the draft space:

.. thumbnail:: /images/manual/data-analysis/space-custom-actions-disabled.png
   :title: Disabled actions in the Custom space
   :alt: Disabled actions in the Custom space
   :align: center
   :width: 80%

#. In the draft space, delete the integration, decoder, KVDB, filter, or rule. To remove all your custom content at once, go to **Ruleset Management** > **Overview** and click **Space actions** > **Clear space**. This removes all integrations, rules, decoders, KVDBs, and filters from the draft space and unsets its root decoder. It doesn't affect detectors.

   .. thumbnail:: /images/manual/data-analysis/space-clear-draft-space.png
      :title: Clear the draft space
      :alt: Clear the draft space
      :align: center
      :width: 80%

#. Go to **Ruleset Management** > **Overview** and click **Space actions** > **Promote**. The Promote page lists the deleted content as ``(remove)``. Promote the content from draft to test.

   .. thumbnail:: /images/manual/data-analysis/space-promote-removed-content.png
      :title: Promote page listing removed content
      :alt: Promote page listing removed content
      :align: center
      :width: 80%

#. Select **Test** in the space selector and promote the content from test to custom.

   .. note::

      If the rule you remove is the only enabled rule of a detector, the promotion to custom fails with "Rule [``<RULE_ID>``] cannot be promoted because it would leave detector [``<DETECTOR_NAME>``] without enabled rules." The promotion from draft to test still succeeds, so the rule is already gone from the test space but stays in the custom space. Stop or delete the detector (**Actions** > **Stop detector** or **Delete** on the detector page) before you start the removal.

   .. thumbnail:: /images/manual/data-analysis/space-detector-stop-delete-actions.png
      :title: Stop or delete a detector
      :alt: Stop or delete a detector
      :align: center
      :width: 80%

   .. note::

      You can't delete a decoder while it's the root decoder of the space. Clear the **Root decoder** field in **Overview** > **Space actions** > **Edit** first, or use **Clear space**.
