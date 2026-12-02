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

## Complete collection sizes

- `husary-warsh-murattal`: 1224.7 MiB
- `yassin-warsh-murattal`: 1217.1 MiB
- `kouchi-warsh-murattal`: 1464.3 MiB
- `qazabri-warsh-murattal`: 1737.4 MiB
- `bilal-ainaoui-warsh-azraq`: 873.5 MiB

The release manifest records byte sizes and SHA-256 hashes for every recording.
