# Backup and Archive System Guide

> **File**: `development_docs/BACKUP_GUIDE.md`  
> **Audience**: Developers and users  
> **Purpose**: Complete documentation of backup, rotation, archiving, and restore procedures  
> **Style**: Detailed, comprehensive

## Overview

MHM uses multiple backup and archiving systems to protect data and manage disk space:

1. **Log Rotation** - Daily rotation of log files
2. **User Data Backups** - Weekly automated backups of user data and config
3. **Message Archives** - Archiving of old messages (>365 days)
4. **Development Tools Rotation** - Archiving of tool outputs and reports
5. **External Archive** - Manual project snapshots

This guide covers both how the systems work and how to restore from backups.

---

## 1. Log Rotation System

### 1.1. Location

- **Code**: `core/logger.py`
- **Active Logs**: `logs/*.log`
- **Backups**: `logs/backups/*.log.YYYY-MM-DD`
- **Archives**: `logs/archive/*.log.YYYY-MM-DD.gz` (compressed)

### 1.2. How It Works

**Rotation Triggers:**
- **Time-based**: Rotates at midnight daily (`when='midnight'`, `interval=1`)
- **Size-based**: Rotates when file exceeds `LOG_MAX_BYTES` (default: 5MB)

**Rotation Rules:**
- Files must be at least **5KB** to rotate (prevents rotating tiny files)
- Files must be at least **1 hour old** to rotate (prevents rotating newly created files)
- Rotated files are moved to `logs/backups/` with date suffix
- **Age-based archival (not a strict file count)**: Daily job at 02:00 compresses rotated copies in `logs/backups/` that are **older than 7 days** into `logs/archive/*.gz` and removes the uncompressed backup copy
- Archived `.gz` copies older than **30 days** are deleted
- Multiple active log streams (for example `app.log`, `errors.log`) mean more than seven files can appear under `logs/backups/` without indicating a failure

**Retention:**
- **Active log**: One current file per logger stream
- **Backups directory**: Recent rotated copies (typically under 7 days old, uncompressed)
- **Archive directory**: Compressed copies from the 7-day archival step; pruned after 30 days
- `LOG_BACKUP_COUNT` (default 7) configures handler rotation behavior; long-term retention is driven by the 7-day compress and 30-day archive prune steps above

**Configuration:**
- `LOG_MAX_BYTES`: Maximum file size before rotation (default: 5242880 = 5MB)
- `LOG_BACKUP_COUNT`: Number of backup files to keep (default: 7)
- `LOG_COMPRESS_BACKUPS`: Enable compression (default: false)
- `LOG_BACKUP_DIR`: Backup directory (default: `logs/backups`)
- `LOG_ARCHIVE_DIR`: Archive directory (default: `logs/archive`)

**Daily Archival:**
- Runs at 02:00 via scheduler
- Compresses logs older than 7 days
- Cleans up archives older than 30 days

### 1.3. Restoring Log Files

**When to Restore:**
- Need to review old log entries
- Investigating past errors or issues
- Recovering deleted log files

**Procedure:**

1. **Locate log backups:**
   - Check `logs/backups/` for rotated log files
   - Check `logs/archive/` for compressed archives

2. **Restore from backups:**
   ```powershell
   # Copy backup log to main log location
   Copy-Item -Path "logs\backups\app.log.2025-12-15" -Destination "logs\app.log.restored"
   ```

3. **Extract compressed logs:**
   ```python
   import gzip
   with gzip.open('logs/archive/app.log.2025-12-10.gz', 'rt') as f:
       content = f.read()
   with open('logs/app.log.restored', 'w') as f:
       f.write(content)
   ```

---

## 2. User Data Backups

### 2.1. Location

- **Code**: `core/backup_manager.py`
- **Backups**: `data/backups/*` (`.mhmenc` full backups and `.zip.enc` per-user backups; older directory and ZIP artifacts may remain plaintext)
- **Scheduler**: `scheduler/manager.py` and `scheduler/maintenance.py` (weekly backup check)

### 2.2. How It Works

**Backup Schedule:**
- **Automatic**: Weekly backups created at 01:00 daily if:
  - No `weekly_backup_*` artifacts exist, OR
  - Last `weekly_backup_*` artifact is 7+ days old

**Backup Contents:**
- Automatic pre-operation backups include a random suffix after the timestamp so repeated operations in one second can retain separate rollback points.
- Encrypted backups with user data include a separate paused SMS recovery image when the SMS database exists. Configuration-only and per-user backups omit it. An unreadable existing SMS database fails the user backup. Ordinary restores leave the live SMS database untouched.
- Desktop Admin > System Health Check counts nonempty encrypted files by naming convention and directories with manifests. Empty files are reported separately. This inventory does not decrypt, validate or prove recoverability.

**Offline SMS recovery drill**

1. Leave the replacement service offline. Validate the selected archive with `BackupManager.validate_backup` and create and validate a separate current safety backup before recovery. Preserve the latest authoritative database.
2. Use `manager.restore_backup_to_path(archive, new_directory, restore_users=False, restore_sms=True)` with string paths and a new, private staging directory. A missing SMS image or an existing directory fails the request. Treat a false result as unusable. The staged SQLite file contains sensitive plaintext and must remain protected.
3. Check `SmsState(staged_path).outbound_pause_status()` for a pause and outstanding attempts. The copy retains receipt IDs, attribution, delivery attempts and suppression digests. It removes phone routing, challenges and reply contexts and suppresses all known numbers. It cannot contain events after the backup. Do not replace an existing database with this copy.
4. Reconcile subsequent STOP/START events, account deletions, inbound IDs and uncertain sends with current records and provider history before switching hosts. Never replay uncertain sends. Require fresh verification and consent, including START for suppressed recipients. Keep SMS disabled if records are incomplete. No automatic cutover or provider reconciliation is performed.

- All user data directories (`data/users/{user_id}/`)
- Non-secret configuration files (`requirements.txt`, `user_index.json`); `.env` credentials are excluded and must be restored from the deployment secret store
> **Note:** Configuration semantics are canonically defined in [CONFIGURATION_REFERENCE.md](../CONFIGURATION_REFERENCE.md) (source of truth: `.env.example`; loader/validation: `core/config.py`).
> Avoid duplicating per-setting definitions outside that reference.
- **Encryption:** New full backups use a versioned Fernet-encrypted ZIP artifact (`.mhmenc`); per-user backups use `.zip.enc`. Both require `BACKUP_ENCRYPTION_KEY`, a Fernet key held in the deployment secret store. Keep an independent recovery copy in a password manager. Do not reuse `GOOGLE_HEALTH_TOKEN_ENCRYPTION_KEY`. The key is not included in backups.
- **Memory limit:** Fernet processes the complete archive in memory. Current local weekly artifacts are about 5–6 MB; reassess the archive format before backup sizes grow substantially.
- **Legacy artifacts:** Existing directory backups and old per-user `.zip` files are not changed or deleted by this implementation. Treat them as plaintext and secret-bearing. M1 remains open until a dated migration or expiry plan is carried out and encrypted restore is proven with the recovered key.
- Backups created before `.env` exclusion may still contain runtime credentials. Treat those artifacts as secret-bearing; M1 also requires a documented migration or expiry plan for legacy plaintext backups.
- Optional: Log files (disabled by default)
- Optional: Project code (via `include_code` parameter)

**Backup Format:**
- Full backups are encrypted `.mhmenc` files containing a ZIP archive.
- Per-user backups are encrypted `.zip.enc` files containing a ZIP archive.
- The full-backup archive includes `manifest.json` with metadata:
  - Backup name and creation timestamp
  - What's included (users, config, logs, code)
  - System info (user count and file count)

New backup creation and restoration fail closed when `BACKUP_ENCRYPTION_KEY` is missing or invalid, or when authentication fails. Live restore also requires the key because it first creates an encrypted safety backup. Restore decrypts into a temporary directory only after authenticating and checking archive paths; the temporary plaintext is removed after the restore operation. Directory backups created by earlier versions remain readable through the legacy directory restore path. Keep the key stable while backups depend on it; re-encrypt retained artifacts before retiring an old key.

**Retention Policy:**
- **Age-based**: Keep backups for 30 days (configurable via `BACKUP_RETENTION_DAYS`)
- **Count-based (non-weekly)**: Keep maximum 10 non-weekly backups (`self.max_backups`)
- **Count-based (weekly)**: Keep a separate weekly window (`WEEKLY_BACKUP_MAX_KEEP`, default 4)
- **Enforcement**: Both policies apply (whichever is stricter)

**Backup Naming:**
- Format: `mhm_backup_YYYYMMDD_HHMMSS.mhmenc` or `weekly_backup_YYYYMMDD_HHMMSS.mhmenc`
- Historical plaintext directories and `.zip` artifacts may still exist

**On-demand per-user zip backups:**
- `storage.user_data_operations.UserDataManager.backup_user_data()` / `storage.user_data_backup.backup_user_data()` creates `user_backup_{user_id}_{timestamp}.zip.enc` in `data/backups/` when saving user data with backup enabled (separate from weekly full backups)

**Manifest-less directory cleanup:**
- Legacy directory backups include `manifest.json`; new encrypted full backups contain the manifest inside the authenticated archive.
- `cleanup_manifest_less_backup_directories()` in `core/backup_manager.py` removes directories under `data/backups/` that lack `manifest.json` and are older than one hour (avoids deleting in-progress creates)
- Runs after `BackupManager` retention and during `core/auto_cleanup.cleanup_old_backup_files()` (monthly auto-cleanup)

**Verification:**
- Automatic verification after creation
- Health monitoring in scheduler
- **2026-12-03 isolated drill:** A synthetic `.mhmenc` backup authenticated, exposed no plaintext marker, and restored matching data to a temporary destination. A synthetic `.zip.enc` per-user backup decrypted to a valid ZIP with matching account metadata and content. Drill data was removed. The drill used the configured key from `.env`; independent recovery from the password-manager copy remains unverified.

### 2.3. Restoring User Data from Backups

**Prerequisites:**
- Backup artifact from `data/backups/` (directory or zip)
- Python environment with MHM installed
- Access to the project directory

**Procedure:**

#### Option A: Using BackupManager (Recommended)

1. **Configure the backup key before creating or restoring encrypted artifacts:**
   - Generate a Fernet key: `python -c "from cryptography.fernet import Fernet; print(Fernet.generate_key().decode())"`
   - Store it in the local `.env` or deployment secret store as `BACKUP_ENCRYPTION_KEY`.
   - Save an independent copy in a password manager. Do not place the recovery copy in the backup directory or Git.

2. **List available backups:**
   ```python
   from core.backup_manager import backup_manager
   backups = backup_manager.list_backups()
   for backup in backups:
       print(f"{backup['file_name']} - {backup['created_at']} - {backup['file_size'] / 1024 / 1024:.2f} MB")
   ```

3. **Restore from backup:**
   ```python
   from core.backup_manager import backup_manager
   
   # Restore user data only
   success = backup_manager.restore_backup(
       backup_path="data/backups/mhm_backup_20251217_120000",
       restore_users=True,
       restore_config=False
   )
   
   # Or restore both users and config
   success = backup_manager.restore_backup(
       backup_path="data/backups/mhm_backup_20251217_120000",
       restore_users=True,
       restore_config=True
   )
   ```

4. **Verify restoration:**
   - Check that user directories exist in `data/users/`
   - Verify user data files (account.json, preferences.json, etc.)
   - Test the application to ensure users can log in

#### Option B: Manual Restore

1. **Open the artifact through MHM:**
   - New `.mhmenc` and `.zip.enc` artifacts must be restored through MHM's backup APIs with `BACKUP_ENCRYPTION_KEY` configured; do not try to extract them as ordinary ZIP files.
   - Older plaintext directory or `.zip` artifacts remain readable as legacy artifacts and should be handled as secret-bearing data.

2. **Verify backup contents:**
   - For encrypted full backups, use `backup_manager.validate_backup(...)` after configuring the key; the manifest is encrypted inside the artifact.
   - For legacy plaintext directories, check `manifest.json` and verify the `users/` directory as before.

3. **Restore user data:**
   - Copy `users/` directory from extracted backup to `data/users/`
   - **WARNING**: This will overwrite existing user data!
   - Make a backup of current data first if needed

4. **Restore config (if needed):**
   - Copy files from `config/` directory to project root
   - **WARNING**: This will overwrite existing config files!
   - Runtime secrets such as `.env` are excluded from backups; restore them separately from the deployment secret store.

---

## 3. Message Archives

### 3.1. Location

- **Code**: `messages/message_data_manager.py` (`archive_old_messages()`), `core/auto_cleanup.py` (monthly orchestration)
- **Active Messages**: `data/users/{user_id}/messages/sent_messages.json`
- **Archives**: `data/users/{user_id}/messages/archives/sent_messages_archive_YYYYMMDD_HHMMSS.json`

### 3.2. How It Works

**Archiving Trigger:**
- Runs during monthly cleanup (every 30 days)
- Only archives messages older than **365 days** (1 year)

**Archiving Process:**
1. Reads `sent_messages.json` for user
2. Separates messages into active (<365 days) and archived (>365 days)
3. Creates archive file with metadata:
   - Total messages archived
   - Date range (oldest to newest)
   - Archive timestamp
4. Updates active file with remaining messages
5. Logs archiving results

**Archive Format:**
```json
{
  "metadata": {
    "version": "2.0",
    "archived_date": "2025-12-17 12:00:00",
    "total_messages": 100,
    "date_range": {
      "oldest": "2024-01-01 00:00:00",
      "newest": "2024-12-31 23:59:59"
    }
  },
  "messages": [...]
}
```

**Retention Policy:**
- Archive files older than **90 days** are deleted during cleanup
- Active messages are kept indefinitely (only old ones are archived)

**Expected Behavior:**
- **Empty archives are normal**: If all messages are less than 365 days old, archives will be empty
- **Archiving is infrequent**: Only runs monthly, so new archives may take time to appear

---

## 4. Development Tools Rotation

### 4.1. Location

- **Code**: `development_tools/shared/file_rotation.py`, `development_tools/shared/output_storage.py`
- **Status Files**: `development_tools/STATUS_BRIEF.md`, `PRIORITIES_BRIEF.md`, `CONSOLIDATED_REPORT.md`
- **Tool Results**: `development_tools/{domain}/jsons/{tool}_results.json`
- **Archives**: `development_tools/reports/archive/` or `{domain}/jsons/archive/`

### 4.2. How It Works

**Rotation Method:**
- Uses `FileRotator` class for status files
- Uses `save_tool_result()` for JSON results
- Rotates existing files before writing new content
- Uses `backup_policy` config (`development_tools/config/development_tools_config.json`) for ownership + category-based retention decisions

**Backup Policy Commands:**
- `python development_tools/run_development_tools.py backup inventory`
  - Builds ownership/producer/output inventory from configured artifact rules.
- `python development_tools/run_development_tools.py backup retention --dry-run`
  - Previews category-B retention actions for development-tools-owned artifacts.
- `python development_tools/run_development_tools.py backup retention --apply`
  - Applies category-B retention actions.
- `python development_tools/run_development_tools.py backup drill`
  - Runs isolated restore drill from latest core backup and writes drill reports.
- `python development_tools/run_development_tools.py backup verify`
  - Runs end-to-end backup health checks (inventory, explicit weekly presence/recency checks, newest-backup validation, and restore drill).

**Retention:**
- Category-B defaults: `max_age_days=90`, `min_keep=7`, `max_keep=30`
- Rules are configurable per artifact via `backup_policy.artifact_rules`

**Archive Naming:**
- Format: `{filename}_{YYYY-MM-DD_HHMMSS}_{counter}.{ext}`
- Counter ensures uniqueness even for same-second rotations

### 4.3. Restoring Development Tools Outputs

**When to Restore:**
- Need to review old analysis results
- Recovering deleted tool outputs
- Comparing current vs. previous results

**Procedure:**

1. **Locate archived outputs:**
   - Status files: `development_tools/reports/archive/`
   - Tool results: `development_tools/{domain}/jsons/archive/`
   - Generated docs: `development_docs/archive/`

2. **Restore status files:**
   ```powershell
   # Copy archived status file
   Copy-Item -Path "development_tools\reports\archive\AI_STATUS_2025-12-15_120000_0001.md" -Destination "development_tools\STATUS_BRIEF.md"
   ```

3. **Restore tool results:**
   ```powershell
   # Copy archived tool result
   Copy-Item -Path "development_tools\functions\jsons\archive\analyze_functions_results_2025-12-15_120000.json" -Destination "development_tools\functions\jsons\analyze_functions_results.json"
   ```

4. **Restore generated documentation:**
   ```powershell
   # Copy archived documentation
   Copy-Item -Path "development_docs\archive\FUNCTION_REGISTRY_DETAIL_2025-12-15_120000_0001.md" -Destination "development_docs\FUNCTION_REGISTRY_DETAIL.md"
   ```

---

## 5. External Archive Directory

### 5.1. Location

- **Path**: `c:\Users\Julie\projects\MHM\Archive\`
- **Status**: Manual artifact storage only, no automation

### 5.2. How It Works

**Purpose:**
- Long-term manually saved artifacts
- Markdown code/documentation context bundles for AI review
- Copies of runtime backup directories when an extra off-repo copy is useful

**Canonical tooling:**
- Restorable runtime backup: `backup_manager.create_backup(include_code=True)` or `python development_tools/run_development_tools.py backup <inventory|retention|drill|verify>`
- Code context bundle: `python development_tools/run_development_tools.py export-code --root . --include-tests --include-dev-tools --out "c:\Users\Julie\projects\MHM\Archive"`
- Documentation context bundle: `python development_tools/run_development_tools.py export-docs --out "c:\Users\Julie\projects\MHM\Archive"`

The former `scripts/create_project_snapshot.py` utility is retired. It mixed restorable-backup semantics with AI-context export semantics while living under ignored `scripts/`; use the tracked backup manager for recovery artifacts and the tracked export commands for LLM-readable snapshots.

### 5.3. Restoring from Manual Artifacts

**Prerequisites:**
- Backup directory or exported artifact from external Archive directory
- Access to project directory
- Enough disk space for the restore target

**Procedure:**

1. **Locate the artifact:**
   - Navigate to `c:\Users\Julie\projects\MHM\Archive\`
   - For recovery, prefer a `BackupManager` directory containing `manifest.json`
   - For AI/code review, use `code_snapshot_*.md` or `docs_snapshot_*.md`

2. **Restore from a backup directory when recovery is needed:**
   ```powershell
   python development_tools/run_development_tools.py backup drill --backup-path "c:\Users\Julie\projects\MHM\Archive\<backup_name>"
   ```

3. **Review contents before copying anything back:**
   - Check `manifest.json` for backup contents
   - Treat Markdown exports as read-only context, not restore payloads

4. **Restore specific components:**
   - **Runtime user/config data**: Use `backup_manager.restore_backup(...)` or the backup drill workflow first
   - **Code/docs**: Prefer Git history; only copy files manually after review

5. **Verify restoration:**
   - Run tests: `python run_tests.py`
   - Check application startup: `python run_headless_service.py start`
   - Verify no import errors or missing files

---

## 6. Compression Files (.gz)

### 6.1. What Are .gz Files?

`.gz` files are compressed files using the gzip algorithm. They reduce file size significantly (often 50-90% smaller) and are used to save disk space for old/archived files.

### 6.2. How to Extract .gz Files

**On Windows:**
- **Right-click** -> "Extract All" (Windows 10/11 built-in support)
- **PowerShell**: `Expand-Archive -Path file.gz -DestinationPath .`
- **7-Zip/WinRAR**: Open and extract like any archive

**Via Python:**
```python
import gzip
with gzip.open('file.log.gz', 'rt') as f:
    content = f.read()
```

**Command Line:**
- Windows: Use 7-Zip or similar tools
- Linux/Mac: `gunzip file.gz` or `gzip -d file.gz`

### 6.3. When Are .gz Files Used?

- Old log files that are archived (saves disk space)
- Long-term backups that are rarely accessed
- Files that are too large but need to be kept

**Note**: The current system has `LOG_COMPRESS_BACKUPS` option but it's set to `false` by default. Enable it to save disk space for old logs.

---

## 7. Unified Retention Policy

All retention policies have been standardized for consistency. This is the authoritative reference.

### 7.1. Retention Categories

1. **Category A: Recovery-Critical Runtime Data**
   - Defaults: `max_age_days=30`, `min_keep=4`, `max_keep=10`
   - Ownership: `core`
2. **Category B: Engineering Artifacts**
   - Defaults: `max_age_days=90`, `min_keep=7`, `max_keep=30`
   - Ownership: `development_tools`
3. **Category C: Git-Canonical Tracked Assets**
   - Local retention disabled (`git` is authoritative)
   - Ownership: `git`

### 7.2. Policy Details

| Artifact Class | Category | Owner | Retention Behavior |
|--------|-----------|------------------|-------------|
| User backup artifacts (`data/backups/*`; directory backups by policy) | A | core | 30d + floor/count guard (`min_keep=4`, `max_keep=10` non-weekly) + separate weekly keep window (`WEEKLY_BACKUP_MAX_KEEP`, default 4) |
| Runtime log archives | A | core | Runtime-managed; recovery-focused retention |
| Generated docs archives | B | development_tools | 90d + floor/count guard (`min_keep=7`, `max_keep=30`) |
| Dev-tools JSON result/cache archives | B | development_tools | 90d + floor/count guard |
| Test logs + coverage artifacts | B | development_tools | 90d + floor/count guard |
| Manual snapshots (if created by tooling) | B | development_tools | 90d + floor/count guard |
| Code files, non-generated docs, changelogs | C | git | No local retention pruning by tooling |

### 7.3. Configuration

Retention policies are configured in:
- Core runtime/user backups: `core/backup_manager.py`, `scheduler/manager.py`, `scheduler/maintenance.py`, `core/logger.py`
- Development-tool artifact policy: `development_tools/config/development_tools_config.json` -> `backup_policy`
- Dev-tools policy engine: `development_tools/shared/backup_policy_models.py`, `development_tools/shared/retention_engine.py`

### 7.4. Policy Rationale

- Keeps recovery-critical runtime state with stricter short-window guarantees (Category A).
- Keeps engineering artifacts long enough for trend/debug workflows (Category B).
- Avoids redundant local backup layers for tracked source-of-truth assets (Category C via Git).

---

## 8. Safety Procedures

### 8.1. Before Restoring

1. **Create a safety backup:**
   ```python
   from core.backup_manager import backup_manager
   safety_backup = backup_manager.create_backup("pre_restore_safety_backup")
   print(f"Safety backup created: {safety_backup}")
   ```

2. **Verify backup integrity:**
   ```python
   from core.backup_manager import backup_manager
   is_valid, errors = backup_manager.validate_backup("data/backups/mhm_backup_YYYYMMDD_HHMMSS")
   if not is_valid:
       print(f"Backup has errors: {errors}")
       # Don't restore from invalid backup!
   ```

3. **For restore drills, use isolated restore path (non-destructive):**
   ```python
   from core.backup_manager import backup_manager
   ok = backup_manager.restore_backup_to_path(
       backup_path="data/backups/mhm_backup_YYYYMMDD_HHMMSS",
       destination="development_tools/reports/backup_drills/manual_drill",
       restore_users=True,
       restore_config=False,
   )
   print(ok)
   ```

3. **Check disk space:**
   - Ensure you have enough space for the restore
   - Check backup file size vs. available space

### 8.2. After Restoring

1. **Verify system state:**
   ```python
   from core.backup_manager import validate_system_state
   is_valid = validate_system_state()
   if not is_valid:
       print("System state validation failed - restore may have issues")
   ```

2. **Test the application:**
   - Start the service: `python run_headless_service.py start`
   - Check for errors in logs
   - Test user login/functionality

3. **Check file permissions:**
   - Ensure restored files have correct permissions
   - Fix any permission issues if needed

### 8.3. Standard Restore Drill Runbook

1. Run inventory and confirm ownership map:
   - `python development_tools/run_development_tools.py backup inventory`
2. Run backup health verify (recommended):
   - `python development_tools/run_development_tools.py backup verify`
3. Run retention preview (optional sanity check):
   - `python development_tools/run_development_tools.py backup retention --dry-run`
4. Run drill:
   - `python development_tools/run_development_tools.py backup drill`
5. Review outputs:
   - `development_tools/reports/jsons/backup_restore_drill_report.json`
6. Verify drill destination contains expected paths and file count per configured checks.

---

## 9. Troubleshooting

### 9.1. Logs Not Rotating

**Problem**: Log files are not rotating as expected.

**Solutions:**
- Check file size: Files under 5KB won't rotate
- Check file age: Files under 1 hour won't rotate
- Check rotation time: Rotation happens at midnight
- Check for errors: Look in `logs/errors.log` for rotation failures

### 9.2. Backups Not Created

**Problem**: Weekly backups are not being created.

**Solutions:**
- Check scheduler: Weekly backups run at 01:00
- Check last weekly backup: Weekly backups are created based on the most recent `weekly_backup_*` artifact age (7+ days)
- Run backup health verify: confirm `weekly_backup_present` and `weekly_backup_recent_enough` checks
- Check disk space: Insufficient space may prevent backups
- Check logs: Look for backup errors in `logs/file_ops.log`

### 9.2.1. Orphan Directories in data/backups

**Problem**: Extra directories under `data/backups/` (for example `*_backup_user_data_v2_*`) without `manifest.json`.

**Solutions:**
- **Expected cleanup**: Manifest-less directories older than one hour are removed automatically by backup retention (`BackupManager._cleanup_old_backups` and monthly `cleanup_old_backup_files`)
- **Manual removal**: Safe to delete after confirming weekly `weekly_backup_*` artifacts exist
- **Not counted by `backup verify`**: Health checks list legacy directories and new `.mhmenc` full backups; per-user `.zip.enc` archives are retained separately and are not restore-drill candidates.

### 9.3. Message Archives Empty

**Problem**: Message archive directories are empty.

**Solutions:**
- **This is normal**: Archives only contain messages >365 days old
- Check message ages: Use PowerShell to check oldest message timestamps
- Wait for monthly cleanup: Archiving runs every 30 days

### 9.4. Can't Extract .gz Files

**Problem**: Unable to extract compressed .gz files.

**Solutions:**
- Use 7-Zip: Free tool that handles .gz files
- Use Python: `gzip` module is built-in
- Use PowerShell: `Expand-Archive` may work depending on Windows version

### 9.5. Backup Not Found

**Problem**: Backup file doesn't exist or can't be found.

**Solutions:**
- Check backup directory: `data/backups/`
- List all backups: `Get-ChildItem data\backups\*`
- Verify backup name and path are correct

### 9.6. Restore Failed

**Problem**: Restore operation failed with errors.

**Solutions:**
1. Check error logs: `logs/errors.log`
2. Verify backup file integrity: `backup_manager.validate_backup(path)`
3. Check disk space: Ensure enough space available
4. Check file permissions: Ensure write access to restore location
5. Confirm `BACKUP_ENCRYPTION_KEY` is configured and matches the key used at creation. New encrypted backups must be restored through MHM; only legacy plaintext directories may be copied manually.

### 9.7. Partial Restore

**Problem**: Only some files were restored.

**Solutions:**
1. Check restore logs for errors
2. Verify encrypted backup contents with `backup_manager.validate_backup(path)`; do not edit encrypted artifacts manually.
3. Restore into an isolated destination and inspect the result before a live restore.
4. Verify system state: `validate_system_state()`

### 9.8. Corrupted Backup

**Problem**: Backup file is corrupted or invalid.

**Solutions:**
1. Try validating: `backup_manager.validate_backup(path)`
2. Check for other backups: List all backups and try a different one
3. Check backup file size: Corrupted files may be smaller than expected
4. Check the key first; a wrong key and a damaged artifact both fail authentication. If the configured key is correct, treat validation failure as corruption and do not restore it.

---

## 10. Best Practices

### 10.1. For Users

1. **Check backups regularly**: Verify `data/backups/` has recent files
2. **Monitor log sizes**: Large log files may indicate rotation issues
3. **Keep external Archive organized**: Use consistent naming for manual backups
4. **Enable compression**: Set `LOG_COMPRESS_BACKUPS=true` to save space

### 10.2. For Developers

1. **Use existing rotation systems**: Don't create new backup mechanisms
2. **Follow retention policies**: Don't keep more backups than configured
3. **Test restore procedures**: Verify backups can be restored
4. **Document new backup systems**: Update this file when adding new systems
5. **Always create a safety backup before restoring**
6. **Validate backups before restoring**
7. **Test the application after restoring**
8. **Keep multiple backup generations**
9. **Document what was restored and when**
10. **Verify system state after restore**

---

## 11. Related Documentation

- [LOGGING_GUIDE.md](../logs/LOGGING_GUIDE.md) - Detailed logging documentation
