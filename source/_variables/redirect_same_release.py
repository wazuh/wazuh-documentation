# -- Redirects within the same release  -------------------------------------------------

# Important: the redirect is relative to the old path

# Usage example
# redirectSameRelease = {
#   '4.7': {
#     '/cloud-service/cold-storage/index.html':
#       '/cloud-service/archive-data/index.html',
#     '/cloud-service/cold-storage/access.html':
#       '/cloud-service/archive-data/access.html',
#   },
#   '4.2': {
#     '/release-notes/release_4_2_0.html':
#       '/release-notes/release-4-2-0.html',
#   }
# }

redirectSameRelease = {
  '5.0': {
    # Temporary: remove this entry in the same PR that publishes an Upgrade guide again, or it overwrites the page.
    '/upgrade-guide/index.html':
      '/migration-guide/index.html',
  },
}
