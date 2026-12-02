# Muslim Companion content

Versioned recordings for optional, complete-Quran downloads in Muslim Companion.
The app pins the SHA-256 and size of every recording and binds recordings to its
reviewed Warsh timing catalog. No application code or private user data is stored
here. Downloads use ordinary GitHub Release assets, not Git LFS or paid Actions.

## Sources and attribution

- Mahmoud Khalil Al-Husary, Yassin Al-Jazairi, Al-Ayoun Al-Kouchi and Omar
  Al-Qazabri: original Warsh recordings served by MP3Quran (https://mp3quran.net).
- Bilal Ainaoui: the existing complete Warsh collection prepared for this app;
  source details and recording hashes accompany the release.
- Short adhkar recordings: al-Shuwayhi; provenance accompanies the release.

Recordings remain the property of their respective rights holders. This repository
claims no ownership and grants no new license over third-party recordings.
Redistribution permissions have not been independently confirmed. The application
and its alignment work are under development; automated integrity checks do not
constitute qualified human listening or scholarly certification.

The Tafsir Center database is deliberately excluded from this repository because
its conflicting reuse terms have only been approved for private local testing.

## App behavior

Open Settings → Downloads in Muslim Companion. Each reciter download contains
all 114 surahs. Completed surahs survive interruption; retry restarts only the
interrupted file. Recordings are hash-verified before becoming playable and are
stored persistently for offline listening. Reciters never download automatically.
The small reminder-voice collection downloads automatically on startup. Written
Quran, adhkar and du’a, fonts and native prayer resources stay in the app.

The preparation workflow is manual-only and uses free standard public runners.
It stores no GitHub Actions artifacts or caches. It only stages draft releases;
published recording versions must not be replaced.

## Collection sizes (decimal MB)

| Reciter ID | Original v1 | Compact v2 | Reduction |
|---|---:|---:|---:|
| husary-warsh-murattal | 1284.2 MB | 1032.4 MB | 19.6% |
| yassin-warsh-murattal | 1276.2 MB | 848.6 MB | 33.5% |
| kouchi-warsh-murattal | 1535.5 MB | 788.8 MB | 48.6% |
| qazabri-warsh-murattal | 1821.8 MB | 951.5 MB | 47.8% |
| bilal-ainaoui-warsh-azraq | 915.9 MB | 915.9 MB | 0.0% |

Content-v1 preserves all original files. Content-v2 uses AAC-LC 64 kbps mono
only for recordings that pass duration and acoustic comparison checks. Original
files are retained whenever a derivative fails; Bilal remains unchanged because
it is already compact. Timing coordinates and canonical Quran text are unchanged.
Receipts and the release manifest pin each original/derivative hash. Automated
checks do not replace qualified listening or scholarly review.

The app preserves complete original collections already installed. Users choose
a full reciter download; nothing streams implicitly. Published versions are
immutable. Preparation workflows are manual, use standard public runners and
store no Actions artifacts or caches.
