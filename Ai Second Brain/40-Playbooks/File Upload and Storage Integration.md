---
status: draft
owner: vault-owner
created: 2026-11-02
last_verified: 2026-12-21
review_by: 2027-03-21
risk: R3
tags: [playbook, backend, storage, uploads, media, security]
sources:
  - https://uploadthing.com/pricing
  - https://docs.uploadthing.com/getting-started/appdir
  - https://docs.uploadthing.com/v7
  - https://developers.cloudflare.com/r2/pricing/
  - https://developers.cloudflare.com/r2/api/s3/api/
  - https://developers.cloudflare.com/r2/buckets/bucket-locks/
  - https://cloudinary.com/pricing
  - https://cloudinary.com/documentation/billing_and_plans
---

# File Upload and Storage Integration

## Scope and Fit

This playbook covers two complementary choices for files in a Next.js and Vercel app: UploadThing for direct, type-safe browser uploads with auth, and Cloudflare R2 for S3-compatible object storage with zero egress for public assets. It also covers when to use Cloudinary instead for transforms and video.

Use UploadThing when the app needs user uploads (avatars, clips, overlays) without proxying through Vercel functions, which have size and time limits. Use R2 when the app needs public assets, clips, or overlays served at scale without egress bills. Use Cloudinary only when image and video transforms, transcoding, or adaptive streaming are the actual need.

Do not proxy uploads through Server Actions, and do not use R2 as a transform service or Cloudinary as a plain file store.

## Trust Boundary

```text
browser -> UploadThing (File Router, auth middleware) -> storage -> onUploadComplete -> Neon metadata
browser -> R2 (presigned URL, scoped) -> public asset via custom domain
untrusted client -> application authentication + authorization -> server only
```

Upload authorization happens in the File Router's middleware, not in the browser. A public R2 asset is public: anything served from a public custom domain must be safe to share with anyone who has the link.

## Prerequisites and Approval Boundaries

- Apply the vault's file-media-ingestion skill for media handling, and its privacy-data-governance skill for what may be uploaded and retained.
- Accept an ADR covering the upload choice per file type (user uploads versus public assets versus transformed media), retention and deletion policy, and cost (see below).
- Security-review the exact File Router rules, presigned-URL scope and expiry, and deletion flow before use.
- Enabling production uploads, changing file-type or size limits, and changing public-asset policy are R3.

## Configuration Inventory

| Name | Exposure | Purpose |
|---|---|---|
| `UPLOADTHING_TOKEN` | Server secret | UploadThing v7 authentication. Single server secret: a base64-encoded JSON object containing app ID, region, and API key, because v7 generates presigned URLs on your server. |
| `UPLOADTHING_SECRET` | Deprecated v6 server secret | Legacy v6 API key. Existing teams must migrate to `UPLOADTHING_TOKEN`. |
| `UPLOADTHING_APP_ID` | Deprecated v6 server config | Legacy v6 application identification. Existing teams must migrate to `UPLOADTHING_TOKEN`. |
| `R2_ACCOUNT_ID` | Server config | R2 account endpoint |
| `R2_ACCESS_KEY_ID` / `R2_SECRET_ACCESS_KEY` | Server secret | R2 S3-compatible authentication |
| `R2_BUCKET` | Server config | R2 bucket for public assets |
| `R2_PUBLIC_DOMAIN` | Public config | Custom domain serving public assets |

For UploadThing v7: set `UPLOADTHING_TOKEN` as the single server secret ([App Router setup](https://docs.uploadthing.com/getting-started/appdir), [v7 migration](https://docs.uploadthing.com/v7)). `UPLOADTHING_SECRET` and `UPLOADTHING_APP_ID` are deprecated v6 variables; migrate existing deployments. Define a File Router with type, size, and count limits plus auth middleware (for example Clerk), an API route, an upload button or dropzone, and an `onUploadComplete` handler that saves metadata to Neon. For R2: use the S3-compatible SDK with the account endpoint, presigned URLs for uploads, a Workers binding where applicable, and a public custom domain for delivery.

## Integration Rules

- Authorize every upload server-side, in middleware, before any bytes are stored. A client-side file-type check is a user-experience feature, not a security control.
- Validate type, size, and count in the File Router or presigned-URL policy, and re-validate on completion. Do not trust the browser's file extension.
- Delete from the storage provider when the app record is deleted. An orphaned file in UploadThing or R2 is a retention and privacy leak.
- Serve public assets from R2's custom domain, not through the app, so delivery does not consume Vercel function invocations or egress.
- Use Cloudinary only for transforms: upload, transformation URL parameters, SDK, and eager variants, with a paid plan and a cache strategy before production video. Verified 2026-12-21 from [Cloudinary billing and plans](https://cloudinary.com/documentation/billing_and_plans) (last updated 2026-12-15): when base-plan credits are exceeded, Cloudinary sends email notifications and upgrade prompts, then eventually auto-disables the account if the overage stays unaddressed. Add-ons with usage quotas hit a hard stop immediately when exhausted. Do not use Cloudinary as the sole origin for high-traffic video on Free.
- Do not assume every S3 feature works on R2. Verified 2026-12-21 from [R2 S3 API compatibility](https://developers.cloudflare.com/r2/api/s3/api/): `PutObjectLockConfiguration`, `PutBucketIntelligentTieringConfiguration`, `PutBucketReplication`, `PutBucketVersioning`, and bucket ACLs (`GetBucketAcl` / `PutBucketAcl`) are not implemented. R2 provides native [Bucket locks](https://developers.cloudflare.com/r2/buckets/bucket-locks/) via the dashboard, `cf r2 buckets locks`, or Wrangler for object retention and immutability. Check the feature the app actually needs.
- Watch operations billing on R2: operations are billed, so chatty small-file workloads can dominate cost even with zero egress.

## Cost Shape

Verified 2026-12-21 from vendor primary sources. Recheck before an ADR is accepted.

UploadThing ([pricing](https://uploadthing.com/pricing)): Free 2GB App (`$0/mo`, 2 GB storage shared across all apps, 7-day audit log retention, unlimited uploads and downloads); 100GB App (`$10/mo`, 100 GB storage, 30-day audit log retention, Regions, Private Files); Usage-based (`$25/mo` for 250 GB included storage, 30-day audit log retention, `$0.08/GB` over 250 GB). Private Files and Regions require a paid plan.

Cloudflare R2 ([pricing](https://developers.cloudflare.com/r2/pricing/)): Standard storage is changing from `$0.015/GB-month` to `$0.0185/GB-month`. New pay-as-you-go subscriptions starting on or after 2027-01-01 pay `$0.0185/GB-month` immediately. Existing PAYG subscriptions started before 2027-01-01 keep `$0.015/GB-month` until 2027-03-15, then move to `$0.0185/GB-month`. Contract customers keep contract rates until renewal. Standard rates: Class A `$4.50/M`, Class B `$0.36/M`, zero egress, first 100,000 buckets included plus `$0.10` per additional bucket per month. Infrequent Access: `$0.01/GB-month` storage, with minimum storage duration billed even if the object is deleted or moved early; Class A `$9.00/M`; Class B `$0.90/M`; data retrieval `$0.01/GB`; zero egress. Free tier: 10 GB-month storage, 1M Class A, and 10M Class B per month, and it applies only to Standard storage, not Infrequent Access. Cloudflare rounds usage up to the next billing unit (for example, 1.1 GB-month bills as 2 GB-month; 1,000,001 operations bill as 2M operations).

Cloudinary ([pricing](https://cloudinary.com/pricing), [billing and plans](https://cloudinary.com/documentation/billing_and_plans), last updated 2026-12-15): Free (`$0`, 25 monthly credits, no credit card required); Plus (`$99/mo` or `$89/mo` yearly, 225 monthly credits); Advanced (`$249/mo` or `$224/mo` yearly, 600 monthly credits); plus Advanced Extra and Pro PAYG (fixed monthly payment plus included credit quota plus overage billing). 1 credit = 1,000 transformations, OR 1 GB storage, OR 1 GB image bandwidth, OR 1 GB video bandwidth on Free (2 GB video bandwidth on self-service paid plans). Transformations and bandwidth use a rolling 30-day window; storage is measured as current total.

## Verification

Before production use, verify in an isolated project: an authorized upload succeeds and its metadata lands in Neon; an unauthorized upload is rejected; an oversized or wrong-type file is rejected server-side; deleting an app record deletes the stored file; a public R2 asset serves from the custom domain with zero app involvement; and a Cloudinary transform renders and is cached.

## Rollback and Recovery

If uploads break, disable the upload button with a clear message rather than accepting files that go nowhere. If a storage credential is exposed, rotate it, re-scope presigned URLs, and audit which files were uploaded or served under the exposed credential.

## Re-Review Triggers

- UploadThing SDK major version, `UPLOADTHING_TOKEN` format, or File Router and auth middleware change
- R2 Standard storage effective-date transitions (2027-01-01 for new PAYG; 2027-03-15 for existing PAYG), Class A/B, Infrequent Access, free-tier, or billable-unit rounding change
- R2 S3 API compatibility change, including Object Lock, versioning, replication, Intelligent-Tiering, or bucket ACL support, or Bucket locks behavior change
- Cloudinary credit conversion, plan, overage, add-on quota, or rolling-window billing change
- New upload types, file-size or count limits, public-asset policy, retention, or deletion-flow change
- Credential leak, unauthorized upload, orphaned object, or unexpected storage or operations cost
