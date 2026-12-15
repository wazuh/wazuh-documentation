###############################################################################
#
# Custom replacements
#
# This file contains the dictionary of custom replacements. Requires the
# variables 'version', 'release' and 'is_latest_release' from
# source/_variables/settings.py
#

import sys
import os
sys.path.append(os.path.abspath("_variables"))
from settings import version, is_latest_release, is_prerelease, release


# === Package repository
# While this version is a prerelease, packages, the GPG key and the installation
# assistant files come from the staging repository. Once it's released and
# settings.py sets is_prerelease to False, they come from the GA repository, with
# no page changes.
if is_prerelease:
    PACKAGES_URL = "https://packages-staging.xdrsiem.wazuh.info/pre-release"
    GPG_KEY_URL = "https://packages-staging.xdrsiem.wazuh.info/key/GPG-KEY-WAZUH"
    APT_SUITE = "unstable"
else:
    PACKAGES_URL = "https://packages.wazuh.com/production"
    GPG_KEY_URL = "https://packages.wazuh.com/key/GPG-KEY-WAZUH"
    APT_SUITE = "stable"

custom_replacements = {
    # === URLs and base URLs
    "|WAZUH_PACKAGES_URL|" : PACKAGES_URL,
    "|WAZUH_GPG_KEY_URL|" : GPG_KEY_URL,
    "|WAZUH_APT_SUITE|" : APT_SUITE,
    "|CHECKSUMS_URL|" : PACKAGES_URL + "/5.x/checksums/wazuh/",
    "|RPM_AGENT_URL|" : PACKAGES_URL + "/5.x/yum/wazuh-agent",
    "|RPM_MANAGER_URL|" : PACKAGES_URL + "/5.x/yum/wazuh-manager",
    "|DEB_AGENT_URL|" : PACKAGES_URL + "/5.x/apt/pool/main/w/wazuh-agent/wazuh-agent",
    "|DEB_MANAGER_URL|" : PACKAGES_URL + "/5.x/apt/pool/main/w/wazuh-manager/wazuh-manager",
    #
    "|CTI_URL|" : "https://cti.wazuh.com/api/v1/catalog/contexts/vd_1.0.0/consumers/vd_4.8.0",
    # Set at build time by the wcs-fields extension (source/_exts/wcs-fields.py)
    "|WCS_FIELDS_PAGE_URL|" : "",
    "|WCS_REF|" : "",
    #
    # === Environment
    "|PYTHON_CLOUD_CONTAINERS_MIN|": "3.8",
    "|PYTHON_CLOUD_CONTAINERS_MAX|": "3.15",
    "|WAZUH_DASHBOARD_YARN_VERSION|": "1.22.22",
    #
    # === Global and Wazuh version (wazuh agent, manager, indexer, and dashboard)
    "|WAZUH_CURRENT_MAJOR|" : "5.x",
    "|WAZUH_CURRENT_MINOR|" : version,
    "|WAZUH_CURRENT|" : release,

    # --- Revision numbers for Wazuh manager package version
    # RPM and Deb manager package revisions
    "|WAZUH_MANAGER_CURRENT_REV|" : "rc3", # RPM and Deb
    # Repository package revision, as in wazuh-manager=<release>-<revision>. Unlike *_CURRENT_REV (the stage in file names), the rc2 repositories publish revision 1.
    "|WAZUH_MANAGER_PKG_REV|" : "1",
    # --- Architectures for Wazuh manager packages
    "|WAZUH_MANAGER_x64_RPM|" : "x86_64",
    "|WAZUH_MANAGER_x64_DEB|" : "amd64",
    "|WAZUH_MANAGER_AARCH64_RPM|" : "aarch64",
    "|WAZUH_MANAGER_ARM64_DEB|" : "arm64",

    # --- Revision numbers for Wazuh agent package version
    # RPM and Deb agent package revisions
    "|WAZUH_AGENT_CURRENT_REV|" : "rc3", # RPM and Deb
    # Repository package revision of the agent packages, as for |WAZUH_MANAGER_PKG_REV|.
    "|WAZUH_AGENT_PKG_REV|" : "1",
    # --- Architectures for Wazuh agent packages
    "|WAZUH_AGENT_x64_RPM|" : "x86_64",
    "|WAZUH_AGENT_x64_DEB|" : "amd64",
    "|WAZUH_AGENT_AARCH64_RPM|" : "aarch64",
    "|WAZUH_AGENT_ARM64_DEB|" : "arm64",

    #
    # === Wazuh indexer version revisions
    "|WAZUH_INDEXER_CURRENT_REV|" : "rc3", # RPM and Deb
    # Repository package revision, as in wazuh-indexer=<release>-<revision>. Unlike *_CURRENT_REV (the stage in file names), the rc2 repositories publish revision 1.
    "|WAZUH_INDEXER_PKG_REV|" : "1",
    #"|WAZUH_INDEXER_CURRENT_REV_DEB|" :
    # --- Architectures for Wazuh indexer packages
    "|WAZUH_INDEXER_x64_RPM|" : "x86_64",
    "|WAZUH_INDEXER_x64_DEB|" : "amd64",
    "|WAZUH_INDEXER_AARCH64_RPM|" : "aarch64",
    "|WAZUH_INDEXER_ARM64_DEB|" : "arm64",
    #
    # === Wazuh dashboard version revisions
    "|WAZUH_DASHBOARD_CURRENT_REV|" : "rc3", # RPM and Deb
    # Repository package revision, as in wazuh-dashboard=<release>-<revision>. Unlike *_CURRENT_REV (the stage in file names), the rc2 repositories publish revision 1.
    "|WAZUH_DASHBOARD_PKG_REV|" : "1",
    # --- Architectures for Wazuh dashboard packages
    "|WAZUH_DASHBOARD_x64_RPM|" : "x86_64",
    "|WAZUH_DASHBOARD_x64_DEB|" : "amd64",
    "|WAZUH_DASHBOARD_AARCH64_RPM|" : "aarch64",
    "|WAZUH_DASHBOARD_ARM64_DEB|" : "arm64",
    #
    # === Versions and revisions for other Wazuh deployments
    #"|WAZUH_CURRENT_MAJOR_AMI|" :
    #"|WAZUH_CURRENT_MINOR_AMI|" :
    "|WAZUH_CURRENT_AMI|" : release,
    "|WAZUH_CURRENT_MAJOR_OVA|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_OVA|" :
    "|WAZUH_CURRENT_OVA|" : release,
    "|WAZUH_CURRENT_OVA_REV|" : "rc3",
    #"|WAZUH_CURRENT_MAJOR_DOCKER|" :
    "|WAZUH_CURRENT_MINOR_DOCKER|" : version,
    "|WAZUH_CURRENT_DOCKER|" : release,
    "|WAZUH_CURRENT_DOCKER_REV|" : "rc3",
    "|WAZUH_CURRENT_OFFLINE_INSTALL_REV|" : "rc3",
    #"|WAZUH_CURRENT_MAJOR_KUBERNETES|" :
    #"|WAZUH_CURRENT_MINOR_KUBERNETES|" :
    "|WAZUH_CURRENT_KUBERNETES|" : release,
    "|WAZUH_CURRENT_KUBERNETES_REV|" : "rc3",
    #"|WAZUH_CURRENT_MAJOR_ANSIBLE|" :
    "|WAZUH_CURRENT_MINOR_ANSIBLE|" : version,
    "|WAZUH_CURRENT_ANSIBLE|" : release,
    "|WAZUH_CURRENT_ANSIBLE_REV|" : "rc3",
    #"|WAZUH_CURRENT_MAJOR_PUPPET|" :
    #"|WAZUH_CURRENT_MINOR_PUPPET|" :
    "|WAZUH_CURRENT_PUPPET|" : release,
    #"|WAZUH_CURRENT_MAJOR_FROM_SOURCES|" :
    "|WAZUH_CURRENT_MINOR_FROM_SOURCES|" : version,
    "|WAZUH_CURRENT_FROM_SOURCES|" : release,
    #"|WAZUH_CURRENT_MAJOR_WIN_FROM_SOURCES|" :
    #"|WAZUH_CURRENT_MINOR_WIN_FROM_SOURCES|" :
    "|WAZUH_CURRENT_WIN_FROM_SOURCES|" : release,
    "|WAZUH_CURRENT_WIN_FROM_SOURCES_REV|" : "1",
    #
    # === Versions and revisions for packages of specific operating systems
    "|WAZUH_CURRENT_MAJOR_WINDOWS|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_WINDOWS|" :
    "|WAZUH_CURRENT_WINDOWS|" : release,
    "|WAZUH_REVISION_WINDOWS|" : "rc3",
    "|WAZUH_CURRENT_MAJOR_OSX|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_OSX|" :
    "|WAZUH_CURRENT_OSX|" : release,
    "|WAZUH_REVISION_OSX|" : "rc3",
    "|WAZUH_CURRENT_MAJOR_SOLARIS|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_SOLARIS|" :
    "|WAZUH_CURRENT_SOLARIS|" : release, # Set here the lesser of WAZUH_CURRENT_MAJOR_SOLARIS10 and 11 values
    #"|WAZUH_REVISION_SOLARIS|" : "1",
    "|WAZUH_CURRENT_MAJOR_SOLARIS10|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_SOLARIS10|" :
    "|WAZUH_CURRENT_SOLARIS10|" : release,
    #"|WAZUH_REVISION_SOLARIS10|" : "1",
    "|WAZUH_CURRENT_MAJOR_SOLARIS11|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_SOLARIS11|" :
    "|WAZUH_CURRENT_SOLARIS11|" : release,
    #"|WAZUH_REVISION_SOLARIS11|" : "1",
    "|WAZUH_CURRENT_MAJOR_SOLARIS10_i386|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_SOLARIS10_i386|" :
    "|WAZUH_CURRENT_SOLARIS10_i386|" : release,
    #"|WAZUH_REVISION_SOLARIS10_i386|" : "1",
    "|WAZUH_CURRENT_MAJOR_SOLARIS10_SPARC|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_SOLARIS10_SPARC|" :
    "|WAZUH_CURRENT_SOLARIS10_SPARC|" : release,
    #"|WAZUH_REVISION_SOLARIS10_SPARC|" : "1",
    "|WAZUH_CURRENT_MAJOR_SOLARIS11_i386|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_SOLARIS11_i386|" :
    "|WAZUH_CURRENT_SOLARIS11_i386|" : release,
    #"|WAZUH_REVISION_SOLARIS11_i386|" : "1",
    "|WAZUH_CURRENT_MAJOR_SOLARIS11_SPARC|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_SOLARIS11_SPARC|" :
    "|WAZUH_CURRENT_SOLARIS11_SPARC|" : release,
    #"|WAZUH_REVISION_SOLARIS11_SPARC|" : "1",
    "|WAZUH_CURRENT_MAJOR_AIX|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_AIX|" :
    "|WAZUH_CURRENT_AIX|" : release,
    "|WAZUH_REVISION_AIX|" : "1",
    "|WAZUH_CURRENT_MAJOR_HPUX|" : "5.x",
    #"|WAZUH_CURRENT_MINOR_HPUX|" :
    "|WAZUH_CURRENT_HPUX|" : release,
    "|WAZUH_REVISION_HPUX|" : "1",
    #
    # === Wazuh module for Filebeat
    "|WAZUH_FILEBEAT|": "0.5",
    #
    # === OpenSearch
    "|OPENSEARCH_DASHBOARDS_VERSION|": "3.6.0",
    #
    # === Elastic
    # --- Filebeat
    "|FILEBEAT_LATEST|" : "7.10.2",
    "|FILEBEAT_LATEST_AMI|" : "7.10.2",
    "|FILEBEAT_LATEST_OVA|" : "7.10.2",
    "|FILEBEAT_CURRENT_REV|" : "2",
    "|FILEBEAT_LATEST_APT_PKG_INSTALL|" : "7.10.2",
    "|FILEBEAT_LATEST_YUM_PKG_INSTALL|" : "7.10.2",
    # --- Open Distro for Elasticsearch
    "|OPEN_DISTRO_LATEST|" : "1.13.2",
    # --- Elasticsearch
    "|ELASTICSEARCH_ELK_LATEST|" : "7.17.13", # Basic license
    "|ELASTICSEARCH_LATEST|" : "7.10.2",
    # --- Other Elastic
    "|ELASTIC_6_LATEST|" : "6.8.8",
    #
    # === Splunk
    "|SPLUNK_LATEST|" : "8.2.8",
    "|WAZUH_SPLUNK_CURRENT|" : release,
    #
    "|SPLUNK_LATEST_MINOR|" : "8.2",
    "|WAZUH_SPLUNK_REV_CURRENT_LATEST|" : "1", # 8.2
    "|WAZUH_SPLUNK_REV_CURRENT_8.1|" : "1",
    #
    # === Tools
    "|WAZUH_CERTS_GENERATOR|": "0.0.4",
    "|CERT_TOOL_VERSION|": version,
    "|YARA_VERSION|": "4.5.5",
}

if is_latest_release:
    custom_replacements["|WAZUH_INDEXER_RPM_PKG_INSTALL|"] = ''
    custom_replacements["|WAZUH_MANAGER_RPM_PKG_INSTALL|"] = ''
    custom_replacements["|WAZUH_DASHBOARD_RPM_PKG_INSTALL|"] = ''
    custom_replacements["|WAZUH_INDEXER_DEB_PKG_INSTALL|"] = ''
    custom_replacements["|WAZUH_MANAGER_DEB_PKG_INSTALL|"] = ''
    custom_replacements["|WAZUH_DASHBOARD_DEB_PKG_INSTALL|"] = ''
    custom_replacements["|FILEBEAT_LATEST_APT_PKG_INSTALL|"] = ''
    custom_replacements["|FILEBEAT_LATEST_YUM_PKG_INSTALL|"] = ''
else:
    custom_replacements["|WAZUH_INDEXER_RPM_PKG_INSTALL|"] = '-' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_INDEXER_PKG_REV|"]
    custom_replacements["|WAZUH_MANAGER_RPM_PKG_INSTALL|"] = '-' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_MANAGER_PKG_REV|"]
    custom_replacements["|WAZUH_DASHBOARD_RPM_PKG_INSTALL|"] = '-' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_DASHBOARD_PKG_REV|"]
    custom_replacements["|WAZUH_INDEXER_DEB_PKG_INSTALL|"] = '=' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_INDEXER_PKG_REV|"]
    custom_replacements["|WAZUH_MANAGER_DEB_PKG_INSTALL|"] = '=' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_MANAGER_PKG_REV|"]
    custom_replacements["|WAZUH_DASHBOARD_DEB_PKG_INSTALL|"] = '=' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_DASHBOARD_PKG_REV|"]
    custom_replacements["|FILEBEAT_LATEST_APT_PKG_INSTALL|"] = '=' + custom_replacements["|FILEBEAT_LATEST_APT_PKG_INSTALL|"] + '-' + custom_replacements["|FILEBEAT_CURRENT_REV|"]
    custom_replacements["|FILEBEAT_LATEST_YUM_PKG_INSTALL|"] = '-' + custom_replacements["|FILEBEAT_LATEST_YUM_PKG_INSTALL|"] + '-' + custom_replacements["|FILEBEAT_CURRENT_REV|"]

if is_latest_release or is_prerelease:
    custom_replacements["|WAZUH_AGENT_RPM_PKG_INSTALL|"] = ''
    custom_replacements["|WAZUH_AGENT_DEB_PKG_INSTALL|"] = ''
    custom_replacements["|WAZUH_AGENT_ZYPP_PKG_INSTALL|"] = ''
else:
    custom_replacements["|WAZUH_AGENT_RPM_PKG_INSTALL|"] = '-' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_AGENT_PKG_REV|"]
    custom_replacements["|WAZUH_AGENT_DEB_PKG_INSTALL|"] = '=' + custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements["|WAZUH_AGENT_PKG_REV|"]
    custom_replacements["|WAZUH_AGENT_ZYPP_PKG_INSTALL|"] = '-' + custom_replacements["|WAZUH_CURRENT|"] + '-' + '1'

# === Git and container image tags
# While this version is a prerelease, a tag is the version plus its stage, such as
# v5.0.0-rc3. Once it's released and settings.py sets is_prerelease to False,
# every tag drops the stage, such as v5.0.0, with no page changes. If a release's
# tags ever carry a suffix, such as v5.0.0-1, set it here once.
# Package file names drop the stage the same way (see "Package file names" below).
GA_TAG_SUFFIX = ''

def tag_name(version_key, revision_key):
    if is_prerelease:
        return custom_replacements[version_key] + '-' + custom_replacements[revision_key]
    return custom_replacements[version_key] + GA_TAG_SUFFIX

custom_replacements["|WAZUH_CURRENT_TAG|"] = tag_name("|WAZUH_CURRENT|", "|WAZUH_MANAGER_CURRENT_REV|")
custom_replacements["|WAZUH_CURRENT_DOCKER_TAG|"] = tag_name("|WAZUH_CURRENT_DOCKER|", "|WAZUH_CURRENT_DOCKER_REV|")
custom_replacements["|WAZUH_CURRENT_KUBERNETES_TAG|"] = tag_name("|WAZUH_CURRENT_KUBERNETES|", "|WAZUH_CURRENT_KUBERNETES_REV|")
custom_replacements["|WAZUH_CURRENT_ANSIBLE_TAG|"] = tag_name("|WAZUH_CURRENT_ANSIBLE|", "|WAZUH_CURRENT_ANSIBLE_REV|")
custom_replacements["|WAZUH_CURRENT_FROM_SOURCES_TAG|"] = tag_name("|WAZUH_CURRENT_FROM_SOURCES|", "|WAZUH_MANAGER_CURRENT_REV|")
custom_replacements["|WAZUH_CURRENT_WIN_FROM_SOURCES_TAG|"] = tag_name("|WAZUH_CURRENT_WIN_FROM_SOURCES|", "|WAZUH_REVISION_WINDOWS|")
custom_replacements["|WAZUH_CURRENT_OSX_TAG|"] = tag_name("|WAZUH_CURRENT_OSX|", "|WAZUH_REVISION_OSX|")

# === Installation assistant files and prerelease options
# While this version is a prerelease, the installation assistant files carry the
# stage, such as wazuh-install-5.0.0-rc3.sh, and the commands add the option that
# installs the prerelease packages. Once settings.py sets is_prerelease to False,
# the files drop the stage, such as wazuh-install-5.0.0.sh, and the option goes
# away. Text that applies only to a prerelease goes in ".. only:: prerelease".
def installer_version(revision_key):
    if is_prerelease:
        return custom_replacements["|WAZUH_CURRENT|"] + '-' + custom_replacements[revision_key]
    return custom_replacements["|WAZUH_CURRENT|"]

custom_replacements["|WAZUH_INSTALLER_VERSION|"] = installer_version("|WAZUH_MANAGER_CURRENT_REV|")
custom_replacements["|WAZUH_OFFLINE_INSTALLER_VERSION|"] = installer_version("|WAZUH_CURRENT_OFFLINE_INSTALL_REV|")
custom_replacements["|WAZUH_INSTALLER_VERSION_PLACEHOLDER|"] = '<VERSION>-<REVISION>' if is_prerelease else '<VERSION>'
custom_replacements["|WAZUH_INSTALL_PRERELEASE_OPTION|"] = ' -d pre-release' if is_prerelease else ''
custom_replacements["|WAZUH_ANSIBLE_PRERELEASE_OPTION|"] = ' -e "source=prerelease"' if is_prerelease else ''

# === Package file names
# While this version is a prerelease, package file names carry the stage, such as
# wazuh-manager-5.0.0-rc3.x86_64.rpm. Once settings.py sets is_prerelease to
# False, they drop it, such as wazuh-manager-5.0.0.x86_64.rpm and
# wazuh-agent-5.0.0.msi, as the GA repository names them, with no page changes.
def file_version(version_key, revision_key):
    if is_prerelease:
        return custom_replacements[version_key] + '-' + custom_replacements[revision_key]
    return custom_replacements[version_key]

custom_replacements["|WAZUH_MANAGER_FILE_VERSION|"] = file_version("|WAZUH_CURRENT|", "|WAZUH_MANAGER_CURRENT_REV|")
custom_replacements["|WAZUH_AGENT_FILE_VERSION|"] = file_version("|WAZUH_CURRENT|", "|WAZUH_AGENT_CURRENT_REV|")
custom_replacements["|WAZUH_INDEXER_FILE_VERSION|"] = file_version("|WAZUH_CURRENT|", "|WAZUH_INDEXER_CURRENT_REV|")
custom_replacements["|WAZUH_DASHBOARD_FILE_VERSION|"] = file_version("|WAZUH_CURRENT|", "|WAZUH_DASHBOARD_CURRENT_REV|")
custom_replacements["|WAZUH_WINDOWS_FILE_VERSION|"] = file_version("|WAZUH_CURRENT_WINDOWS|", "|WAZUH_REVISION_WINDOWS|")
custom_replacements["|WAZUH_OSX_FILE_VERSION|"] = file_version("|WAZUH_CURRENT_OSX|", "|WAZUH_REVISION_OSX|")
