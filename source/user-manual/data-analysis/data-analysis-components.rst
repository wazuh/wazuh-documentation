.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Spaces, integrations, decoders, filters, KVDBs, enrichment, rules, and detectors turn raw logs into normalized events and create findings. Learn about each component in this section.

.. _data_analysis_components:

Data analysis components
========================

Wazuh data analysis :ref:`policies <data_analysis_key_concepts>` are managed through the **Ruleset management** dashboard. This centralized interface allows users to configure and operate all elements of the data analysis workflow. From the dashboard, users can create and manage decoders, KVDBs, detectors, and detection rules that define how events are parsed, enriched, and analyzed.

The sections below follow the order of the workflow. Spaces and integrations hold your content. Decoders, filters, KVDBs, and enrichment turn raw logs into normalized events. Rules and detectors evaluate those events and create findings.

.. topic:: Contents

   .. toctree::
      :maxdepth: 1

      content-management
      space
      integration
      events
      filters
      decoders
      helper-functions
      key-value-databases
      enrichment
      rules
      detectors
      findings
