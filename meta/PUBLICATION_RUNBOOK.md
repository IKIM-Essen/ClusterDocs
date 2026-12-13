# RCC documentation publication runbook

## Current RCC origin and completed-rollout edition

The researcher-facing documentation is served at
<https://rcc.ikim.uk-essen.de/docs/>. The Essen site repository owns its source
pin, generated pages, site overlay and publication manifest. Updating this
repository or merging a documentation PR does not update that live site.

For the completed-rollout edition, keep publication behind the corresponding
service rollout, as requested by Folker. The present-tense feature descriptions
and `documentation_edition: completed_rollout` identify the writing target;
they do not certify live acceptance. Keep the existing preview review and
service-owner receipts attached to the source change. No new release gate is
introduced here.

The current site-owned procedure is recorded in
`rcc-site-essen/web/clusterdocs.source.yml`:

1. Select the reviewed ClusterDocs source commit and run
   `python tools/validate_repo.py` with `ci/requirements.txt`.
2. In the site checkout, refresh the existing machine-class overlay through
   `scripts/render-machine-classes.py`. Build with that site's
   `web/clusterdocs-overlay` and the `builder_*` options from its source file.
   Preserve the site's name, light/dark setting, legal links, Analysis link
   setting and status-badge setting. The overlay adds local pages without
   replacing the shared guides.
3. Check the generated links and review the built pages at desktop and mobile
   widths. Check navigation, local search, long tables/code, the external
   notebook and local-AI guides, and the seqdata example. Keep unverified media
   omitted; written documentation does not depend on releasing old recordings.
4. Prepare the replacement `web/clusterdocs` tree and sorted `SHA256SUMS`
   using the site's existing procedure. Update its source commit, file count,
   overlay digest and manifest digest, and the existing
   `web_rcc_docs_manifest_sha256` pin together. Use the existing site review and
   promotion route for those changes; retain the previous source and generated
   tree for rollback.
5. The existing RCC web playbook publishes only when
   `web_rcc_docs_publication_enabled` is enabled and the pinned manifest and
   every generated file match. The site owner verifies the served revision and
   the user journeys after publication. A successful local build does not
   establish that this deployment happened.

The source file remains authoritative for exact build options. Do not copy an
older option set from this runbook or use the legacy workflow below to bypass
the site-owned route. Retain the source/manifest identities and publication
receipt on the existing site change, without creating a separate approval
queue.

## Retained legacy GitHub Pages and media procedure

The remainder preserves the earlier GitHub Pages/media handoff for its
original artifacts and review records. It is not the publication route for the
current RCC-origin documentation. In particular, its `docs-site` branch,
`gh-pages` push, `site_status: production` and 17-video release requirements
must not be treated as prerequisites for a text-only site-owned RCC build.
Media publication still requires its own correct source, review and reachable
serving location; no media status is changed by a documentation release.

This replaces the content of the existing GitHub Pages site while keeping media
deployment, online verification, link activation, and site publication as
separate guarded steps. A failure leaves the generated site without dead video
links.

## Fixed targets and content set

- Site URL: <https://ikim-essen.github.io/ClusterDocs/>
- Media URL: <https://docs.ikim.uk-essen.de/media/rcc-onboarding/>
- Media web root: `/srv/www/docs/media/rcc-onboarding`
- Reviewed local MP4 source: `new-videos/`
- Manifest: `config/media-manifest.yml`
- Media set: 17 MP4 files, 122,808,554 bytes total
- Media-set checksum receipt: `9bcbc20ff36123e77dc103f7619444b17b08c4d09aaa43fff1a1316bcef1ab11`

The site publishes no local MP4 copies, GitHub media URLs, general downloads
tree, source captions, narration downloads, or office-document downloads. The
only versioned download is the validated RCC Expedition archive and its outer
checksum. WebVTT captions and posters are built into the site as player assets.

## 1. Verify the exact handoff before copying it

From the ClusterDocs worktree that will be deployed, run:

```bash
python tools/validate_repo.py
python tools/media_gate.py --local-dir new-videos
python tools/rollout_readiness.py --manual-review
```

The media gate must report `PASS (17 videos)`. It checks the manifest filename
set, exact size, SHA-256, H.264 1280×720 video, stereo AAC audio, and duration.
Do not deploy an extra file or substitute a same-named file with another hash.

## 2. Deploy the separate media vhost and fixed media directory

Deploy the reviewed RCC `docs.ikim.uk-essen.de` static-vhost configuration with
document root `/srv/www/docs`. Copy exactly the 17 files from `new-videos/` into
`/srv/www/docs/media/rcc-onboarding`; directories must be readable/executable
by the web service and MP4 files must be read-only to it. Do not publish the
temporary upload directory or point the vhost into a user or project tree.

Before DNS cut-over, test the intended hostname through the deployment network.
The final listener must provide a trusted certificate for
`docs.ikim.uk-essen.de`, serve MP4s as `video/mp4`, support byte ranges with
HTTP 206 and `Content-Range`, and serve the exact manifest bytes. Directory
listing is not required and should remain disabled.

## 3. Verify the released URL before enabling players

After DNS and TLS are live, run the full online gate:

```bash
python tools/media_gate.py \
  --base-url https://docs.ikim.uk-essen.de/media/rcc-onboarding
```

This range-tests and fully downloads all 17 videos. It must report
`media publication gate: PASS (17 videos)`. Also test one class in Firefox with
captions enabled. A successful home page or one successful MP4 is insufficient.

## 4. Activate video links with one reviewed configuration change

Only after the online gate passes, change these two values in
`config/media-manifest.yml`:

```yaml
status: verified_live
preview_links: enabled
```

Record the verification time and result in the deployment change. Both values
are required: changing only one keeps the build fail-closed and emits the
“Video not yet released” notice instead of an MP4 URL.

Rebuild and prove that all 17 unique RCC URLs—and no local or GitHub media
URLs—are present:

```bash
python tools/build_site.py --output site-preview
python tools/check_site_links.py site-preview
```

Review the course overview, Classes 1, 6, 7, 16, and 17, one caption track, seeking
within a video, mobile layout, and Firefox playback before production cut-over.

## 5. Publish the site

Complete `ADMIN_CHECKLIST.md`, record the required human content reviews, set
`site_status: production`, and run:

```bash
python tools/validate_repo.py
python tools/rollout_readiness.py
python tools/build_site.py --production --output site-production
python tools/check_site_links.py site-production
```

Site deployment is owned by the manually dispatched Gitea workflow in
`.gitea/workflows/deploy-production.yml`. GitHub Actions remains a manual
validation fallback and must never hold production deployment credentials or
deploy the site. The workflow replaces the generated content of the existing
`IKIM-Essen/ClusterDocs` `gh-pages` branch; it does not create another Pages
project.

Before the first dispatch, provision these repository secrets in Gitea only:

- `CLUSTERDOCS_GITHUB_PAGES_DEPLOY_KEY`: a dedicated write-enabled deploy key
  for only the ClusterDocs GitHub repository; and
- `CLUSTERDOCS_GITHUB_SSH_HOST_KEY`: the reviewed, pinned GitHub SSH host-key
  line.

Follow `meta/GITEA_GITHUB_PAGES_DEPLOYMENT.md`. The workflow accepts only the
`docs-site` branch, checks out the exact event SHA through the RCC runner
helper, runs every production gate, creates a normal child commit of the
current `gh-pages` head, pushes without force, and verifies the published
commit. It emits `.nojekyll` and a `CNAME` file containing exactly
`docs.ikim.uk-essen.de`, the Pages custom domain.

After GitHub Pages serves the new commit, re-run the online media gate and
Firefox playback acceptance, then perform the novice acceptance tasks
immediately against the live site. Novice acceptance does not block the initial
switch, but it blocks declaring rollout complete; a blocking safety or
task-completion finding requires rollback or a corrected release.

Since 2026-11-07 `docs.ikim.uk-essen.de` is the GitHub Pages custom domain,
and the RCC web service no longer serves that hostname. The media plan above,
which used the same hostname on the RCC web service, therefore needs a new
media location before `preview_links` may be enabled.

## Rollback

Keep the previous `gh-pages` commit and media directory until post-release
acceptance completes. If the media path fails, immediately set
`preview_links: disabled_until_verified_live` and rebuild; this removes all
player URLs without introducing a local or third-party fallback. Roll back the
site with a new commit restoring the previously accepted generated tree; do not
force-rewrite `gh-pages`. Never replace an MP4 in place without updating the
manifest hash, cache key, staged-set receipt, and verification evidence.
