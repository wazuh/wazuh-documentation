.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Security enrichment augments normalized events with contextual data such as geo/ASN attributes and threat intelligence matches. Learn more in this section.

.. _data_analysis_enrichment:

Enrichment
==========

Enrichment adds context to normalized events. Geo enrichment adds the geographic location and autonomous system number (ASN) of IP addresses, and IOC enrichment adds threat intelligence matches from the Wazuh Cyber Threat Intelligence (CTI) feed. To turn them on, select them in the settings of the space, as described in :ref:`Enabling enrichments <data_analysis_enabling_enrichments>`. Enrichment only adds fields defined in the Wazuh Common Schema (WCS).

.. _data_analysis_pre_enrichment:

Pre-enrichment
--------------

Pre-enrichment runs right after decoding: it tags each event with its space in ``wazuh.space.name``, removes temporary fields whose names start with ``_`` by default, because a policy setting controls it, and drops events that a decoder marked as discarded unless **Index discarded events** is on. To change that setting, go to **Ruleset management > Overview**, select the draft or standard space, and click **Space actions > Edit**.

Enrichment
----------

The available enrichments are:

-  Geo enrichment (geo/ASN lookups)

-  IOC enrichment (threat intelligence / CTI matching): one for each indicator type in the Wazuh CTI feed, such as IP addresses, domain names, URLs, and file hashes. The space settings list every type the feed provides.

Enrichment only adds context when lookups or matches succeed. Events continue even if no enrichment applies.

Geo enrichment
^^^^^^^^^^^^^^

Geo enrichment adds geographic and autonomous system context for the IP addresses in an event, such as ``source.ip`` and ``destination.ip``. To turn it on, select **Geolocation** in the space settings, as described in :ref:`Enabling enrichments <data_analysis_enabling_enrichments>`.

When a valid IP is found and a lookup succeeds, geo enrichment may populate fields such as:

-  Geographic attributes: country, city, region, continent, timezone.

-  Coordinate data: latitude and longitude, for mapping and geo-dashboards.

-  ASN attributes: AS number and AS organization name.

**Processed event**:

.. code-block:: json

   {
     "source": {
       "ip": "8.8.8.8",
       "geo": {
         "country_name": "United States",
         "location": {
           "lat": 37.751,
           "lon": -97.822
         }
       },
       "as": {
         "number": 15169,
         "organization": {
           "name": "Google LLC"
         }
       }
     }
   }

IOC enrichment
^^^^^^^^^^^^^^

IOC enrichment checks event fields against the indicators of compromise in the Wazuh CTI feed. It covers these indicator types:

-  IP addresses and connection-based indicators.

-  Domains and hostnames.

-  URLs.

-  Hashes and other supported indicator values.

For network indicators, IOC enrichment matches the IP address and port of the event as a pair, such as ``source.ip`` and ``source.port``.

If an IOC match is found, the event is enriched with threat context in the ``wazuh.threat.enrichments`` list, which can include:

-  Indicator metadata (type, ID, feed/provider, first/last seen).

-  Software or campaign information (name, alias, malware type).

-  Tags used by the CTI provider (for example, "Botnet", "C2", AS number tags).

-  The event fields that triggered the match (for example, ``source.ip``, ``destination.ip``).

**Processed event**:

.. code-block:: json

   {
     "wazuh": {
       "threat": {
         "enrichments": [
           {
             "indicator": {
               "type": "ipv4-addr",
               "ip": "203.0.113.10"
             },
             "matched": {
               "field": "destination.ip"
             }
           }
         ]
       }
     }
   }

.. thumbnail:: /images/manual/data-analysis/ruleset-management-enrichment.png
   :title: Ruleset Management enrichment
   :alt: Ruleset Management enrichment
   :align: center
   :width: 80%

.. _data_analysis_enabling_enrichments:

Enabling enrichments
^^^^^^^^^^^^^^^^^^^^

The enrichment options are **Geolocation**, **Connection**, **URL full**, **URL domain**, **Hash MD5**, **Hash SHA1**, and **Hash SHA256**. The Standard space has all of them on, and the Draft space starts with none. To choose them, go to **Ruleset management > Overview**, select the Draft or Standard space, click **Space actions > Edit**, and select them in **Enrichments**:

.. thumbnail:: /images/manual/data-analysis/security-analytics-space-enrichment-settings.png
   :title: Space enrichment data source settings
   :alt: Space enrichment data source settings
   :align: center
   :width: 80%
