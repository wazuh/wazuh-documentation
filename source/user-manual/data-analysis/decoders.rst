.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Decoders normalize raw events into structured documents that conform to the Wazuh Common Schema. Learn how to build custom decoders in this section.

.. _data_analysis_decoders:

Decoders
========

Decoders normalize raw events into structured documents that conform to the Wazuh Common Schema (WCS). When a decoder accepts an event, it runs a series of transformations that extract values, normalize fields, and map data to the correct schema fields.

Events enter the decoder tree through the root decoder, then move through a branch of child decoders. Each child decoder performs a more specialized layer of parsing, field extraction, and normalization, progressively refining the event until it reaches its final structured form.

Promoting a space requires a root decoder. To set one, see :ref:`Set the root decoder of the space <data_analysis_set_root_decoder>`.

.. thumbnail:: /images/manual/data-analysis/decoder-tree-flow.png
   :title: Decoder tree
   :alt: Decoder tree
   :align: center
   :width: 80%

The above image shows a logical decoder tree.

.. _data_analysis_custom_decoders:

Custom decoders
---------------

Custom decoders are managed through the draft, test, and custom spaces on the Wazuh Ruleset management dashboard. To create a decoder in an integration, test it with Log test, and promote it, see :ref:`Create a security analytics detection workflow <data_analysis_detection_workflow>`.

A decoder is a YAML asset with three stages: ``check``, ``parse``, and ``normalize``. Each stage uses literal values, field references, and :ref:`helper functions <data_analysis_helper_functions>`. A decoder accepts or rejects an event in its ``check`` stage, before it maps any fields.

Each decoder defines the:

-  ``check`` stage: Boolean conditions that decide whether the decoder applies to the event. Write the conditions as a list, such as ``- _json.action: string_eq("ALLOW")``, or as one conditional expression string, such as ``"$dns.response_code == NOERROR"``. Both forms appear in the examples in this document.

-  ``parse|<field>`` stage: An ordered list of parser patterns that the normalization engine tries against the value of ``<field>``. :ref:`Parser expressions <data_analysis_parser_expressions>` describes their syntax.

-  ``normalize`` stage: One or more blocks that run ``check/parse|/map`` in order to populate WCS fields. The ``map`` block is a transformation stage inside a decoder's normalize section that sets or modifies event fields (using literals, field references, or functions) without affecting whether the event is accepted.

Conceptually, a decoder asset looks like this:

.. code-block:: yaml
   :emphasize-lines: 3, 5

   name: decoder/custom-mylog/0
   enabled: true
   check:
     - event.original: contains("MyProduct")
   normalize:
     - map:
         - _json: parse_json($event.original)
     - check:
         - _json.some_field: exists()
       map:
         - event.category: "network"
         - source.ip: $_json.src_ip

Identifying the input field and format
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

Most decoders start from ``event.original`` for raw log text or JSON, or from a field a previous decoder has already created (such as ``_message``, ``_json``). You decide which :ref:`helper function <reference_helper_functions>` to use based on the event format:

-  ``parse_json()`` for JSON logs.

-  ``parse_kv()`` for ``k=v`` style logs.

-  ``parse_csv()`` or ``parse_dsv()`` for delimited logs.

-  ``regex_extract()`` to capture custom regex matches into fields.

**Example:** Parse a JSON firewall log that arrives as a string in ``event.original``:

.. code-block:: yaml
   :emphasize-lines: 6

   name: decoder/custom-firewall-json/0
   enabled: true

   normalize:
     - map:
         - _json: parse_json($event.original)

Here ``_json`` is a temporary field. Fields whose names start with ``_``, such as ``_raw_message`` or ``_parsed_ts``, hold intermediate values during decoding, and Wazuh removes them before indexing. They are not part of the Wazuh Common Schema. Decoders can read and write these fields as an event moves through the decoder tree, so different decoders can share intermediate parsing results or flags.

Adding a check stage to target the right events
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The ``check`` stage is used to target the right events. It uses check helpers such as ``contains()`` and ``starts_with()`` to determine whether the decoder processes the event.

**Example:**

.. code-block:: yaml
   :emphasize-lines: 2, 3

   check:
     - event.original: contains("firewall")
     - event.original: starts_with("{")
   normalize:
     - map:
         - _json: parse_json($event.original)

The above example shows that ``check`` lines use check helpers (``contains``, ``starts_with``). Both conditions must evaluate to true for the decoder to accept the event.

Normalizing parsed data into WCS fields
^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

The normalize stage maps parsed fields to WCS fields using mapping helpers, transforms, or direct references.

**Example:**

.. code-block:: yaml

   normalize:
     - map:
         - event.kind: "event"
         - event.category: "network"
         - event.type: "connection"
         - network.transport: $_json.transport
         - source.ip: $_json.src_ip
         - source.port: to_int($_json.src_port)
         - destination.ip: $_json.dst_ip
         - destination.port: to_int($_json.dst_port)
         - event.outcome: $_json.action

This example uses:

-  Direct references, such as ``$_json.src_ip``.

-  Map helpers like ``to_int()`` to convert a number, such as a float, to an integer. To convert a string, such as a port parsed from text, use ``parse_long()``.

Conditional normalize blocks
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

A ``normalize`` array can have multiple blocks, each with its own ``check`` and ``map``, evaluated in order. For example, this treats ``action=ALLOW`` and ``action=DENY`` differently:

.. code-block:: yaml

   normalize:
     - check:
         - _json.action: string_eq("ALLOW")
       map:
         - event.outcome: "success"

     - check:
         - _json.action: string_eq("DENY")
       map:
         - event.outcome: "failure"

Here, ``string_eq`` is a check helper used as a condition inside ``normalize``.

**Practical example**

The following log is a sample from a network device:

.. code-block:: none

   FW: conn src=10.0.0.5 src_port=34567 dst=192.168.1.10 dst_port=443 proto=tcp action=ALLOW

The following decoder YAML parses the key-value fields from the log and maps them to WCS fields:

.. code-block:: yaml

   name: decoder/custom-fw-kv/0
   enabled: true
   metadata:
     description: "Custom firewall key=value logs"
     title: "Custom firewall key-value decoder"
     author: "Security Team"
     version: "1.0.0"

   check:
     - event.original: starts_with("FW:")
     - event.original: contains("conn ")

   parse|event.original:
     - "FW: conn <_kv_text>"

   normalize:
     - map:
         - _kv: parse_kv($_kv_text, '=', ' ', "'", '\\')
         - event.kind: "event"
         - event.category: "network"
         - event.type: "connection"

         - source.ip: $_kv.src
         - source.port: parse_long($_kv.src_port)
         - destination.ip: $_kv.dst
         - destination.port: parse_long($_kv.dst_port)
         - network.transport: lowercase($_kv.proto)

     - check:
         - _kv.action: string_eq("ALLOW")
       map:
         - event.outcome: "success"

     - check:
         - _kv.action: string_eq("DENY")
       map:
         - event.outcome: "failure"

This example uses:

-  ``parse|event.original`` is a parser stage that uses the pattern ``FW: conn <_kv_text>`` to capture the ``key=value`` text in the temporary field ``_kv_text``.

-  ``parse_kv`` splits the ``key=value`` pairs of the log line, such as ``src=10.0.0.5`` and ``dst=192.168.1.10``.

-  ``starts_with``, ``contains``, and ``string_eq`` are check helpers.

-  ``parse_long`` converts the port strings to integers, and ``lowercase`` normalizes the casing of the protocol name.

-  The pre-enrichment cleanup removes the temporary fields ``_kv_text`` and ``_kv``.

.. _data_analysis_parser_expressions:

Parser expressions
------------------

A ``parse|<field>`` stage lists one or more parser expressions. The normalization engine tries them in order against the value of ``<field>`` and keeps the first one that matches the whole value. If none matches, the stage fails and the decoder rejects the event. Inside a ``normalize`` block, a failed ``parse`` stage only skips the rest of that block.

A parser expression combines literal text with field expressions in angle brackets. Literal text must match exactly and is case-sensitive. The field expressions are:

-  ``<field>`` captures a value into a WCS field. The type of the field selects the parser, so ``<source.ip>`` matches only an IPv4 or IPv6 address.

-  ``<_name>`` captures a value into a temporary field. Temporary field names start with ``_``, use the ``text`` parser by default, and are removed by the pre-enrichment cleanup. A name that is neither a WCS field nor a temporary field makes the decoder fail to load.

-  ``<field/argument>`` passes arguments to the parser. For a date field, the argument is the date format, for example ``<event.start/ANSIC>``. For a temporary field, the first argument names the parser, for example ``<_port/long>`` or ``<_ts/date/RFC3164>``.

-  ``<?field>`` makes a single field optional.

-  ``(?...)`` makes a group optional. For example, ``(?:<source.port>)`` matches an optional colon followed by a port, so ``[<source.ip>(?:<source.port>)]`` matches both ``[203.0.113.50]`` and ``[203.0.113.50:34567]``. A group can't contain another group, and two groups can't follow each other.

-  ``<~>`` matches text and discards it.

The parsers you can name for a temporary field are ``long``, ``double``, ``float``, ``integer``, ``short``, ``byte``, ``unsigned_long``, ``half_float``, ``scaled_float``, ``bool``, ``text``, ``literal``, ``quoted``, ``between``, ``alphanumeric``, ``binary``, ``ip``, ``uri``, ``fqdn``, ``file``, ``useragent``, ``date``, ``json``, ``xml``, ``csv``, ``dsv``, ``kv``, and ``ignore``.

The predefined date formats are ``ANSIC``, ``UnixDate``, ``RubyDate``, ``RFC822``, ``RFC822Z``, ``RFC850``, ``RFC1123``, ``RFC1123Z``, ``RFC3339``, ``RFC3164``, ``SYSLOG``, ``ISO8601``, ``ISO8601Z``, ``HTTPDATE``, ``NGINX_ERROR``, and ``POSTGRES``. You can also give a format string with ``%`` specifiers, such as ``%Y-%m-%d %T``.

In literal text, escape ``<``, ``?``, ``(``, ``)``, and ``\`` with a backslash. In the arguments of a field expression, escape ``/``, ``>``, and ``\``.

The Apache error log decoder in :ref:`Create custom decoders <data_analysis_create_custom_decoders>` uses this expression:

.. code-block:: none

   [<event.start/ANSIC>] [<log.logger>:<log.level>] [pid <process.pid>(?:tid <process.thread.id>)] <message>

It matches the bracketed timestamp as an ``ANSIC`` date, the module and the level separated by a colon, the process ID with an optional thread ID, and the rest of the line as the message.
