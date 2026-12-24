.. Copyright (C) 2015, Wazuh, Inc.

.. meta::
   :description: Build the Wazuh dashboard components and assemble the Wazuh dashboard package.

Wazuh dashboard
===============

The Wazuh dashboard package is assembled from seven repositories. Build each one, zip the results, then run ``build-packages.sh`` from the wazuh-dashboard repository.

Requirements
------------

-  Docker.
-  nvm and Yarn |WAZUH_DASHBOARD_YARN_VERSION|. After ``nvm install``, install Yarn with ``npm install -g yarn@|WAZUH_DASHBOARD_YARN_VERSION|``.
-  ``zip``, ``unzip``, ``gzip``, ``brotli``, ``curl``, and ``jq``.

Build the components
--------------------

Set ``GIT_REF`` to the release tag of each repository, such as ``v|WAZUH_CURRENT_TAG|``. The ``main`` plugin also uses ``GIT_REF`` to download resources from the wazuh-indexer-plugins repository, so that ref must exist there.

#. Build the Wazuh dashboard core. For ``arm64``, use ``--linux-arm`` instead of ``--linux``.

   .. code-block:: console
      :emphasize-lines: 1, 2

      $ GIT_REF=<GIT_REF>
      $ WZD=<WORK_DIR>/wazuh-dashboard
      $ git clone -b $GIT_REF https://github.com/wazuh/wazuh-dashboard.git $WZD
      $ cd $WZD
      $ nvm install $(cat $WZD/.nvmrc)
      $ nvm use $(cat $WZD/.nvmrc)
      $ yarn osd bootstrap
      $ yarn build-platform --linux --skip-os-packages --release

#. Build the security plugin.

   .. code-block:: console

      $ git clone -b $GIT_REF https://github.com/wazuh/wazuh-security-dashboards-plugin.git $WZD/plugins/wazuh-security-dashboards-plugin
      $ cd $WZD/plugins/wazuh-security-dashboards-plugin
      $ yarn
      $ yarn build

#. Build the four Wazuh plugins of the wazuh-dashboard-plugins repository: ``main``, ``wazuh-core``, ``wazuh-check-updates``, and ``wazuh-ai-assistant``.

   .. code-block:: console

      $ git clone -b $GIT_REF https://github.com/wazuh/wazuh-dashboard-plugins.git $WZD/plugins/wazuh-dashboard-plugins
      $ cd $WZD/plugins/wazuh-dashboard-plugins
      $ nvm install $(cat $WZD/plugins/wazuh-dashboard-plugins/.nvmrc)
      $ nvm use $(cat $WZD/plugins/wazuh-dashboard-plugins/.nvmrc)
      $ cp -r $WZD/plugins/wazuh-dashboard-plugins/plugins/* $WZD/plugins/
      $ for p in main wazuh-core wazuh-check-updates wazuh-ai-assistant; do cd $WZD/plugins/$p && GIT_REF=$GIT_REF yarn && OPENSEARCH_DASHBOARDS_VERSION=$(jq -r .pluginPlatform.version package.json) yarn build; done

#. Build the reporting, alerting, and notifications plugins.

   .. code-block:: console

      $ for r in wazuh-dashboard-reporting wazuh-dashboard-alerting wazuh-dashboard-notifications; do git clone -b $GIT_REF https://github.com/wazuh/$r.git $WZD/plugins/$r && cd $WZD/plugins/$r && yarn && yarn build; done

#. Build the security analytics plugin. It takes ``GIT_REF`` for both the install and the build.

   .. code-block:: console

      $ git clone -b $GIT_REF https://github.com/wazuh/wazuh-dashboard-security-analytics.git $WZD/plugins/wazuh-dashboard-security-analytics
      $ cd $WZD/plugins/wazuh-dashboard-security-analytics
      $ GIT_REF=$GIT_REF yarn
      $ GIT_REF=$GIT_REF yarn build

#. Zip the outputs.

   .. code-block:: console
      :emphasize-lines: 1

      $ PKG=<WORK_DIR>/packages
      $ mkdir -p $PKG
      $ zip -r -j $PKG/dashboard-package.zip $WZD/target/opensearch-dashboards-3.*.*-linux-*.tar.gz
      $ zip -r -j $PKG/security-package.zip $WZD/plugins/wazuh-security-dashboards-plugin/build/security-dashboards-3.*.*.0.zip
      $ zip -r -j $PKG/reporting-package.zip $WZD/plugins/wazuh-dashboard-reporting/build/reportsDashboards-3.*.*.zip
      $ zip -r -j $PKG/security-analytics-package.zip $WZD/plugins/wazuh-dashboard-security-analytics/build/security-analytics-dashboards-3.*.*.0.zip
      $ zip -r -j $PKG/alerting-package.zip $WZD/plugins/wazuh-dashboard-alerting/build/alertingDashboards-3.*.*.0.zip
      $ zip -r -j $PKG/notifications-package.zip $WZD/plugins/wazuh-dashboard-notifications/build/notifications-dashboards-3.*.*.0.zip
      $ zip -r -j $PKG/wazuh-package.zip $WZD/plugins/wazuh-check-updates/build/wazuhCheckUpdates-3.*.*.zip $WZD/plugins/main/build/wazuh-3.*.*.zip $WZD/plugins/wazuh-core/build/wazuhCore-3.*.*.zip $WZD/plugins/wazuh-ai-assistant/build/wazuhAiAssistant-3.*.*.zip

Build the package
-----------------

Build the commit identifier from the short SHA of each repository, in this order:

.. code-block:: console

   $ SHA=$(git -C $WZD rev-parse --short HEAD)-$(git -C $WZD/plugins/wazuh-dashboard-plugins rev-parse --short HEAD)-$(git -C $WZD/plugins/wazuh-security-dashboards-plugin rev-parse --short HEAD)-$(git -C $WZD/plugins/wazuh-dashboard-reporting rev-parse --short HEAD)-$(git -C $WZD/plugins/wazuh-dashboard-security-analytics rev-parse --short HEAD)-$(git -C $WZD/plugins/wazuh-dashboard-alerting rev-parse --short HEAD)-$(git -C $WZD/plugins/wazuh-dashboard-notifications rev-parse --short HEAD)

Then run ``build-packages.sh``. The package options take a URL, so pass local files as ``file://`` followed by the absolute path.

.. code-block:: console

   $ cd $WZD/dev-tools/build-packages
   $ bash build-packages.sh --commit-sha $SHA -r 1 --deb -b file://$PKG/dashboard-package.zip -a file://$PKG/wazuh-package.zip -rp file://$PKG/reporting-package.zip -s file://$PKG/security-package.zip -sa file://$PKG/security-analytics-package.zip -al file://$PKG/alerting-package.zip -no file://$PKG/notifications-package.zip

+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| Option                                    | Description                                   | Default                                     |
+===========================================+===============================================+=============================================+
| ``-c``, ``--commit-sha``                  | Commit identifier in the package name         | The short SHA of the wazuh-dashboard commit |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``-r``, ``--revision``                    | Package revision                              | ``1``                                       |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``--deb``, ``--rpm``, ``--tar``           | Package format                                | None                                        |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``--all-platforms``                       | Build every format                            | Off                                         |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``--arm``                                 | Build for ``arm64`` instead of ``x64``        | Off                                         |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``--production``                          | Use the production package name               | Off                                         |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``-b``, ``-a``, ``-s``, ``-rp``, ``-sa``, | URLs of the seven zip files: dashboard, Wazuh | Required                                    |
| ``-al``, ``-no``                          | plugins, security, reporting, security        |                                             |
|                                           | analytics, alerting, and notifications        |                                             |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``--debug``, ``--silent``                 | Output mode                                   | Off                                         |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+
| ``--retry-attempts``, ``--retry-delay``   | Retries of transient steps                    | ``3``, ``15`` seconds                       |
+-------------------------------------------+-----------------------------------------------+---------------------------------------------+

The package lands in ``$WZD/dev-tools/build-packages/output``. It includes the credential resolver from ``dev-tools/build-packages/credentials/``, which runs on the Node.js runtime the package bundles.
