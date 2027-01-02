-- Notat lexicon community: members, comments, notes, suggestions, corrections. Nothing is public before review.
-- AUTOINCREMENT: an id is never used twice, so an approval can never land on another text.
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, provider TEXT NOT NULL, sub TEXT NOT NULL, ident TEXT NOT NULL, email TEXT, name TEXT, blocked INTEGER NOT NULL DEFAULT 0, news INTEGER NOT NULL DEFAULT 0, created INTEGER NOT NULL, UNIQUE(provider, sub));
CREATE TABLE IF NOT EXISTS sessions (hash TEXT PRIMARY KEY, uid INTEGER NOT NULL, exp INTEGER NOT NULL);
CREATE INDEX IF NOT EXISTS sessions_uid ON sessions(uid);
CREATE TABLE IF NOT EXISTS posts (id INTEGER PRIMARY KEY AUTOINCREMENT, uid INTEGER NOT NULL, entry TEXT NOT NULL, title TEXT NOT NULL DEFAULT '', lang TEXT NOT NULL, kind TEXT NOT NULL CHECK (kind IN ('comment','note','suggest','edit')), name TEXT NOT NULL, body TEXT NOT NULL, src TEXT NOT NULL DEFAULT '', status TEXT NOT NULL DEFAULT 'pending' CHECK (status IN ('pending','approved','rejected')), reply TEXT NOT NULL DEFAULT '', edited INTEGER NOT NULL DEFAULT 0, created INTEGER NOT NULL, queued INTEGER NOT NULL, reviewed INTEGER);
CREATE INDEX IF NOT EXISTS posts_entry ON posts(entry, status, kind, created);
CREATE INDEX IF NOT EXISTS posts_status ON posts(status, created);
CREATE INDEX IF NOT EXISTS posts_uid ON posts(uid, created);
-- Reviewers are added here by hand, never in the code: INSERT INTO reviewers VALUES ('name@example.com');
CREATE TABLE IF NOT EXISTS reviewers (email TEXT PRIMARY KEY);
-- ident = one-way fingerprint of the sign-in account. Limits and bans survive deleting the account; no name or e-mail is kept for them.
CREATE TABLE IF NOT EXISTS quota (ident TEXT NOT NULL, day TEXT NOT NULL, what TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (ident, day, what));
CREATE TABLE IF NOT EXISTS banned (ident TEXT PRIMARY KEY, at INTEGER NOT NULL);
-- how many times a member was refused, by reason; dropped after 90 quiet days
CREATE TABLE IF NOT EXISTS strikes (ident TEXT NOT NULL, reason TEXT NOT NULL, n INTEGER NOT NULL, at INTEGER NOT NULL, PRIMARY KEY (ident, reason));
-- proof of each yes and each stop for the mailing list
CREATE TABLE IF NOT EXISTS consents (id INTEGER PRIMARY KEY AUTOINCREMENT, uid INTEGER NOT NULL, act TEXT NOT NULL, lang TEXT NOT NULL, wording TEXT NOT NULL, at INTEGER NOT NULL);
-- daily totals only, no personal data
CREATE TABLE IF NOT EXISTS totals (day TEXT NOT NULL, what TEXT NOT NULL, n INTEGER NOT NULL, PRIMARY KEY (day, what));
CREATE TABLE IF NOT EXISTS settings (k TEXT PRIMARY KEY, v TEXT NOT NULL);
