.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Follow one Microsoft Defender event through log data analysis in Wazuh: test it with Log test, see how the Wazuh manager normalizes and enriches it, and how detectors match rules and generate findings.

Log data analysis
===================

The sections below follow one Microsoft Defender event through log data analysis with the **Log test** tool.

After the Wazuh agent forwards a log, Wazuh analyzes it in two stages:

-  Normalization, decoding, and enrichment: the Wazuh manager converts the event to the Wazuh Common Schema (WCS).
-  Rule matching and findings visualization: detectors in the Wazuh indexer match the event against rules and generate findings.

Log test
----------

Use **Log test** to see how Wazuh normalizes a sample log and which rules it matches, without sending the log from an agent. It helps when you write or debug custom decoders, rules, and key-value databases (KVDBs). Log test runs the rules of the integration you select under **Detection**. Without an integration, it normalizes the event and skips detection.

Navigate to **Ruleset management** > **Log test** in the Wazuh dashboard. Select **Standard** in the space selector. Under **Detection**, select **normalized-threats** in **Integration**. Paste the following sample log in **Log event**, then click **Test**:

.. code-block:: xml

   <Event xmlns='http://schemas.microsoft.com/win/2004/08/events/event'><System><Provider Name='Microsoft-Windows-Windows Defender' Guid='{11cd958a-c507-4ef3-b3f2-5fd9dfbd2c78}'/><EventID>1117</EventID><Version>0</Version><Level>4</Level><Task>0</Task><Opcode>0</Opcode><Keywords>0x8000000000000000</Keywords><TimeCreated SystemTime='2026-08-06T20:39:12.9746442Z'/><EventRecordID>1950</EventRecordID><Correlation ActivityID='{6293b76a-a6ee-46c3-bf56-c71189d7b2c5}'/><Execution ProcessID='3552' ThreadID='6288'/><Channel>Microsoft-Windows-Windows Defender/Operational</Channel><Computer>WIN-DN3Q5IPRSI7</Computer><Security UserID='S-1-5-18'/></System><EventData><Data Name='Product Name'>Microsoft Defender Antivirus</Data><Data Name='Product Version'>4.18.26070.9</Data><Data Name='Detection ID'>{1EF10FB9-2C1B-41E0-8B61-02E68E07DF0A}</Data><Data Name='Detection Time'>2026-08-06T20:38:59.462Z</Data><Data Name='Unused'></Data><Data Name='Unused2'></Data><Data Name='Threat ID'>2147965967</Data><Data Name='Threat Name'>Ransom:Win64/Conti.RS!MTB</Data><Data Name='Severity ID'>5</Data><Data Name='Severity Name'>Severe</Data><Data Name='Category ID'>50</Data><Data Name='Category Name'>Ransomware</Data><Data Name='FWLink'>https://go.microsoft.com/fwlink/?linkid=37020&amp;name=Ransom:Win64/Conti.RS!MTB&amp;threatid=2147965967&amp;enterprise=0</Data><Data Name='Status Code'>3</Data><Data Name='Status Description'></Data><Data Name='State'>2</Data><Data Name='Source ID'>3</Data><Data Name='Source Name'>Real-Time Protection</Data><Data Name='Process Name'>C:\Windows\explorer.exe</Data><Data Name='Detection User'>WIN-DN3Q5IPRSI7\Test</Data><Data Name='Unused3'></Data><Data Name='Path'>file:_C:\Users\Test\Downloads\6d59bb6a9874b9b03ce6ab998def5b93f68dadedccad9b14433840c2c5c3a34e.exe</Data><Data Name='Origin ID'>1</Data><Data Name='Origin Name'>Local machine</Data><Data Name='Execution ID'>1</Data><Data Name='Execution Name'>Suspended</Data><Data Name='Type ID'>0</Data><Data Name='Type Name'>Concrete</Data><Data Name='Pre Execution Status'>0</Data><Data Name='Action ID'>2</Data><Data Name='Action Name'>Quarantine</Data><Data Name='Unused4'></Data><Data Name='Error Code'>0x00000000</Data><Data Name='Error Description'>The operation completed successfully. </Data><Data Name='Unused5'></Data><Data Name='Post Clean Status'>0</Data><Data Name='Additional Actions ID'>0</Data><Data Name='Additional Actions String'>No additional actions required</Data><Data Name='Remediation User'>NT AUTHORITY\SYSTEM</Data><Data Name='Unused6'></Data><Data Name='Security intelligence Version'>AV: 1.457.30.0, AS: 1.457.30.0, NIS: 1.457.30.0</Data><Data Name='Engine Version'>AM: 1.1.26070.7, NIS: 1.1.26070.7</Data></EventData></Event>

.. thumbnail:: /images/manual/log-data-collection/wazuh-log-test.gif
   :title: GIF showing a sample log test
   :alt: Animation of Log test in the Wazuh dashboard: the Standard space, normalized-threats selected in Integration, a Windows Defender sample event, and the Normalization and Detection results.
   :align: center
   :width: 80%

Normalization, decoding, and enrichment
-----------------------------------------

In the decoding phase, the Wazuh manager uses decoders and KVDBs to parse, normalize, and enrich each incoming log. In this example, three decoders match the sample, and the normalized event below lists them in ``wazuh.integration.decoders``.

To view a decoder, go to **Ruleset management** > **Decoders** and search for its name, for example, ``decoder/windows-defender/0``.

.. thumbnail:: /images/manual/log-data-collection/standard-decoder.gif
   :title: GIF showing a Standard decoder
   :alt: Animation of the Decoders page in the Wazuh dashboard: a search for decoder/windows-defender/0 and the decoder details.
   :align: center
   :width: 80%

In the **Log test** result, the **Normalization** tab shows the normalized event:

.. code-block:: json

   {
     "event": {
       "category": [
         "malware"
       ],
       "action": "malware-quarantined",
       "outcome": "success",
       "start": "2026-08-06T20:39:12.9746442Z",
       "code": "1117",
       "original": "<Event xmlns='http://schemas.microsoft.com/win/2004/08/events/event'><System><Provider Name='Microsoft-Windows-Windows Defender' Guid='{11cd958a-c507-4ef3-b3f2-5fd9dfbd2c78}'/><EventID>1117</EventID><Version>0</Version><Level>4</Level><Task>0</Task><Opcode>0</Opcode><Keywords>0x8000000000000000</Keywords><TimeCreated SystemTime='2026-08-06T20:39:12.9746442Z'/><EventRecordID>1950</EventRecordID><Correlation ActivityID='{6293b76a-a6ee-46c3-bf56-c71189d7b2c5}'/><Execution ProcessID='3552' ThreadID='6288'/><Channel>Microsoft-Windows-Windows Defender/Operational</Channel><Computer>WIN-DN3Q5IPRSI7</Computer><Security UserID='S-1-5-18'/></System><EventData><Data Name='Product Name'>Microsoft Defender Antivirus</Data><Data Name='Product Version'>4.18.26070.9</Data><Data Name='Detection ID'>{1EF10FB9-2C1B-41E0-8B61-02E68E07DF0A}</Data><Data Name='Detection Time'>2026-08-06T20:38:59.462Z</Data><Data Name='Unused'></Data><Data Name='Unused2'></Data><Data Name='Threat ID'>2147965967</Data><Data Name='Threat Name'>Ransom:Win64/Conti.RS!MTB</Data><Data Name='Severity ID'>5</Data><Data Name='Severity Name'>Severe</Data><Data Name='Category ID'>50</Data><Data Name='Category Name'>Ransomware</Data><Data Name='FWLink'>https://go.microsoft.com/fwlink/?linkid=37020&amp;name=Ransom:Win64/Conti.RS!MTB&amp;threatid=2147965967&amp;enterprise=0</Data><Data Name='Status Code'>3</Data><Data Name='Status Description'></Data><Data Name='State'>2</Data><Data Name='Source ID'>3</Data><Data Name='Source Name'>Real-Time Protection</Data><Data Name='Process Name'>C:\\Windows\\explorer.exe</Data><Data Name='Detection User'>WIN-DN3Q5IPRSI7\\Test</Data><Data Name='Unused3'></Data><Data Name='Path'>file:_C:\\Users\\Test\\Downloads\\6d59bb6a9874b9b03ce6ab998def5b93f68dadedccad9b14433840c2c5c3a34e.exe</Data><Data Name='Origin ID'>1</Data><Data Name='Origin Name'>Local machine</Data><Data Name='Execution ID'>1</Data><Data Name='Execution Name'>Suspended</Data><Data Name='Type ID'>0</Data><Data Name='Type Name'>Concrete</Data><Data Name='Pre Execution Status'>0</Data><Data Name='Action ID'>2</Data><Data Name='Action Name'>Quarantine</Data><Data Name='Unused4'></Data><Data Name='Error Code'>0x00000000</Data><Data Name='Error Description'>The operation completed successfully. </Data><Data Name='Unused5'></Data><Data Name='Post Clean Status'>0</Data><Data Name='Additional Actions ID'>0</Data><Data Name='Additional Actions String'>No additional actions required</Data><Data Name='Remediation User'>NT AUTHORITY\\SYSTEM</Data><Data Name='Unused6'></Data><Data Name='Security intelligence Version'>AV: 1.457.30.0, AS: 1.457.30.0, NIS: 1.457.30.0</Data><Data Name='Engine Version'>AM: 1.1.26070.7, NIS: 1.1.26070.7</Data></EventData></Event>",
       "kind": "event",
       "dataset": "defender",
       "severity": 4,
       "type": [
         "info"
       ]
     },
     "file": {
       "path": "C:\\Users\\Test\\Downloads\\6d59bb6a9874b9b03ce6ab998def5b93f68dadedccad9b14433840c2c5c3a34e.exe"
     },
     "host": {
       "name": "WIN-DN3Q5IPRSI7"
     },
     "process": {
       "executable": "C:\\Windows\\explorer.exe"
     },
     "threat": {
       "software": {
         "name": "Ransom:Win64/Conti.RS!MTB"
       }
     },
     "user": {
       "name": "WIN-DN3Q5IPRSI7\\Test"
     },
     "wazuh": {
       "event": {
         "id": "5469a03a-df74-4273-bd8d-7e355f4cf049"
       },
       "integration": {
         "decoders": [
           "decoder/core-wazuh-message/0",
           "decoder/windows-event/0",
           "decoder/windows-defender/0"
         ],
         "name": "windows",
         "category": "system-activity"
       },
       "space": {
         "name": "standard"
       },
       "protocol": {
         "queue": 1,
         "location": "-"
       }
     },
     "@timestamp": "2026-11-12T15:41:11.361871644Z",
     "log": {
       "level": "information"
     }
   }

To learn more about decoders, see the :doc:`decoders syntax section </user-manual/data-analysis/decoders>`.

Rule matching and findings visualization
------------------------------------------

In this phase, detectors in the Wazuh indexer compare normalized events against the rules and generate findings. Each finding combines the matched rule metadata with the normalized event data, providing the context needed to investigate the activity. Detectors run on a schedule, so a finding can take a few minutes to appear. To view findings, go to **Threat intelligence** > **Threat Hunting** > **Findings** in the Wazuh dashboard.

By default, detectors generate findings for rules of every level: ``informational``, ``low``, ``medium``, ``high``, and ``critical``. In this scenario, the log triggers a ``high`` finding.

In the **Log test** result, click the **Detection** tab, then click the rule title, **Malware file detected - {{file.path}}**, to view its details. To open the rule on the **Rules** page, click **View this rule**.

.. thumbnail:: /images/manual/log-data-collection/standard-rule.gif
   :title: GIF showing a Standard rule
   :alt: Animation of the Malware file detected rule: the Detection tab in Log test, View this rule, the Rules page, and the rule details in YAML.
   :align: center
   :width: 80%

On the **Rules** page, click the **View rule details** icon in the **Actions** column of the rule, then click **YAML** in the **Rule details** flyout to see the rule definition. The ``supports`` field under ``metadata`` is optional. It lists the platforms or products the rule is meant for, and this rule leaves it empty.

.. code-block:: yaml

   id: e042f947-36a0-578d-9fa9-98cf65b35f95
   logsource:
     product: normalized-threats
     category: malware
   tags:
     - attack.execution
     - attack.impact
     - attack.t1204
     - attack.t1059
   falsepositives:
     - >-
       Security research and controlled malware analysis environments; exclude them
       by host.name together with the analysis folder in file.path
     - >-
       Antivirus test files (EICAR) used to check that protection works; exclude
       the test by file.name together with the test host.name
   level: high
   status: stable
   enabled: true
   detection:
     condition: >-
       selection and not filter_rootcheck and not
       filter_asr_vulnerable_driver_block and filter_has_path
     filter_asr_vulnerable_driver_block:
       event.code: '1121'
       event.dataset: defender
       rule.id: 56A863A9-875E-4185-98A7-B882C64B5CE5
       wazuh.protocol.location: EventChannel
     filter_has_path:
       file.path: '*'
     filter_rootcheck:
       wazuh.integration.name: wazuh-rootcheck
     selection:
       event.action:
         - malware-detected
         - malware-quarantined
         - malware-blocked
         - malware-cleaned
       event.category|contains: malware
   metadata:
     title: Malware file detected - {{file.path}}
     author: Wazuh, Inc.
     description: >
       Detects when malware, ransomware, or other malicious software is identified
       on a host and the affected file path is known. Covers detection, quarantine,
       blocking, and cleaning actions from EDR, AV, and EPP platforms. Immediate
       investigation is required to determine scope and prevent lateral spread.
     references:
       - https://attack.mitre.org/techniques/T1204/
       - https://attack.mitre.org/techniques/T1059/
     documentation: >-
       Investigate: confirm the file in file.path and the detection name the source
       gives (rule.name, threat.software.name or threat.indicator.name). Check
       which process and user wrote or ran the file, whether the product removed,
       blocked or only reported it (event.action), and look for the same file name
       or hash on other hosts. A detection inside a malware analysis or security
       test folder is the usual benign case.


       Blind spots: A source whose decoder writes no file.path is not seen
       (filter_has_path), and neither is an event whose category is not malware or
       whose action is not one of the four listed. Wazuh rootcheck findings are
       excluded (filter_rootcheck): rootcheck rules read them. Microsoft Defender
       ASR blocks (event 1121) of the ASR rule Block abuse of exploited vulnerable
       signed drivers (56A863A9-875E-4185-98A7-B882C64B5CE5) are excluded
       (filter_asr_vulnerable_driver_block): a known vulnerable signed driver is
       not malware, and that block belongs to a dedicated windows-defender rule at
       T1068 (precedent P24). The exclusion matches the ASR rule GUID as Defender
       writes it, in uppercase; every other ASR rule GUID and every other Defender
       event keeps this finding.
     supports:
       - ''
     modified: '2026-11-19'
   mitre:
     tactic:
       id:
         - TA0002
         - TA0040
       name:
         - Execution
         - Impact
     technique:
       id:
         - T1204
         - T1059
       name:
         - User Execution
         - Command and Scripting Interpreter
   compliance:
     fedramp:
       - SI-3
     gdpr:
       - Article 32
       - Article 33
       - Article 5
     hipaa:
       - 164.308(a)(5)(ii)(B)
     nis2:
       - IR-6.9
     nist_800_53:
       - SI-3
     pci_dss:
       - 5.2.2
     tsc:
       - CC6.8

You can create custom integrations that include decoders, KVDBs, and rules to analyze logs not covered by the :doc:`standard policy </user-manual/data-analysis/key-concepts>`. To learn how to create custom rules and decoders, refer to :doc:`create a security analytics detection workflow </user-manual/data-analysis/detection-workflow>`.
