.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Install Python and Pip on the Wazuh agent you are using to monitor Google Cloud, and the Google Cloud pip dependencies.

Installing dependencies
=======================

The Google Cloud integration runs on a Wazuh agent. Install the required dependencies on that Wazuh agent before configuring the integration.

Python
------

The Google Cloud integration is compatible with Python 3.8 to 3.15.

If Python 3 is not installed on the Wazuh agent, use the following commands to install it.

.. note::

   -  Python 3.8 - 3.10 have reached end of support.
   -  We recommend using Python 3.11 or later.

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # apt-get update && apt-get install python3

   .. group-tab:: Yum

      .. code-block:: console

         # yum update && yum install python3

Install the required Python modules using Pip. If Pip is not installed on the Wazuh agent, use the following command to install it.

.. tabs::

   .. group-tab:: APT

      .. code-block:: console

         # apt-get update && apt-get install python3-pip

   .. group-tab:: Yum

      .. code-block:: console

         # yum update && yum install python3-pip

Google Cloud pip dependencies
------------------------------

The `google-cloud-pubsub <https://pypi.org/project/google-cloud-pubsub/>`__ and `google-cloud-storage <https://pypi.org/project/google-cloud-storage/>`__ packages provide Python clients for Google Cloud Pub/Sub and Cloud Storage.

On Debian and Ubuntu, first install the ``typing_extensions`` package with ``--ignore-installed``. The newer copy is installed next to the one from the system package, which pip can't remove:

.. code-block:: console

   # pip3 install --break-system-packages --ignore-installed typing_extensions

Run the following command to install the required dependencies. On Python 3.8–3.10, remove the ``--break-system-packages`` option:

.. code-block:: console

   # pip3 install --break-system-packages google-api-core==2.19.2 google-cloud-pubsub==2.21.5 google-cloud-storage==2.19.0 pytz==2020.1

Check that the modules load. The command prints nothing when the install worked:

.. code-block:: console

   # python3 -c "from google.cloud import pubsub_v1, storage"

.. note::

   When using a virtual environment, remove the ``--break-system-packages`` option from the command, and update the shebang of the ``/var/ossec/wodles/gcloud/gcloud`` script to the interpreter of your virtual environment, for example ``#!/<PATH_TO_YOUR_VIRTUAL_ENVIRONMENT>/bin/python3``.
