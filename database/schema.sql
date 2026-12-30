CREATE DATABASE IF NOT EXISTS unitbreach
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE unitbreach;

-- 1. Subjects (EEE, EP, MFC)
CREATE TABLE IF NOT EXISTS subjects (
    subject_code   VARCHAR(10)  NOT NULL,
    name           VARCHAR(100) NOT NULL,
    total_units    TINYINT      NOT NULL DEFAULT 5,
    doors_per_unit TINYINT      NOT NULL DEFAULT 20,
    PRIMARY KEY (subject_code)
);

-- 2. Players / Users
CREATE TABLE IF NOT EXISTS users (
    id         BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    username   VARCHAR(60)     NOT NULL,
    email      VARCHAR(150)    DEFAULT NULL,
    created_at TIMESTAMP       NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_users_username (username),
    UNIQUE KEY uq_users_email (email)
);

-- 3. Doors (1..100 per subject, mapped across Units 1..5)
CREATE TABLE IF NOT EXISTS doors (
    id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    subject_code     VARCHAR(10)     NOT NULL,
    door_number      SMALLINT        NOT NULL,
    unit_number      TINYINT         NOT NULL,
    title            VARCHAR(150)    NOT NULL,
    clue             TEXT            NOT NULL,
    question         TEXT            NOT NULL,
    reference_answer TEXT            NOT NULL,
    created_at       TIMESTAMP       NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    UNIQUE KEY uq_doors_subject_number (subject_code, door_number),
    KEY idx_doors_subject_unit (subject_code, unit_number),
    CONSTRAINT fk_doors_subject
        FOREIGN KEY (subject_code) REFERENCES subjects (subject_code)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CONSTRAINT chk_door_number CHECK (door_number BETWEEN 1 AND 100),
    CONSTRAINT chk_unit_number CHECK (unit_number BETWEEN 1 AND 5)
);

-- 4. Player Attempts & Unlock History
CREATE TABLE IF NOT EXISTS attempts (
    id               BIGINT UNSIGNED NOT NULL AUTO_INCREMENT,
    user_id          BIGINT UNSIGNED DEFAULT NULL,
    subject_code     VARCHAR(10)     NOT NULL,
    door_number      SMALLINT        NOT NULL,
    submitted_answer TEXT            NOT NULL,
    unlocked         BOOLEAN         NOT NULL DEFAULT FALSE,
    score            DECIMAL(4, 2)   NOT NULL DEFAULT 0.00,
    time_remaining   SMALLINT        NOT NULL DEFAULT 480,
    created_at       TIMESTAMP       NOT NULL DEFAULT CURRENT_TIMESTAMP,
    PRIMARY KEY (id),
    KEY idx_attempts_user_subject (user_id, subject_code, unlocked, door_number),
    KEY idx_attempts_door (subject_code, door_number),
    CONSTRAINT fk_attempts_user
        FOREIGN KEY (user_id) REFERENCES users (id)
        ON DELETE SET NULL
        ON UPDATE CASCADE,
    CONSTRAINT fk_attempts_subject
        FOREIGN KEY (subject_code) REFERENCES subjects (subject_code)
        ON DELETE CASCADE
        ON UPDATE CASCADE,
    CONSTRAINT chk_attempt_door_number CHECK (door_number BETWEEN 1 AND 100),
    CONSTRAINT chk_attempt_score CHECK (score BETWEEN 0.00 AND 1.00),
    CONSTRAINT chk_attempt_timer CHECK (time_remaining BETWEEN 0 AND 480)
);

-- Default subject rows
INSERT IGNORE INTO subjects (subject_code, name, total_units, doors_per_unit) VALUES
    ('eee', 'Electrical & Electronics Engineering', 5, 20),
    ('ep',  'Engineering Physics', 5, 20),
    ('mfc', 'Mathematical Foundation for Computing', 5, 20);