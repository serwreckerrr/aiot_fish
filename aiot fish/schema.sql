-- =========================
-- ROLE
-- =========================
CREATE TABLE Role (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    RoleName VARCHAR(100) NOT NULL UNIQUE,
    MoTa TEXT
);

-- =========================
-- USER
-- =========================
CREATE TABLE User (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    Role_ID INT NOT NULL,
    TenDangNhap VARCHAR(100) NOT NULL UNIQUE,
    MatKhau VARCHAR(255) NOT NULL,
    TrangThai TINYINT,
    CONSTRAINT fk_user_role
        FOREIGN KEY (Role_ID) REFERENCES Role(ID)
);

-- =========================
-- LOG
-- =========================
CREATE TABLE Log (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    User_ID INT NOT NULL,
    LogType VARCHAR(50),
    SourceType VARCHAR(50),
    Acknowledged BOOLEAN,
    MoTa TEXT,
    CreatedAt DATETIME NOT NULL,
    CONSTRAINT fk_log_user
        FOREIGN KEY (User_ID) REFERENCES User(ID)
);

-- =========================
-- KHUVUC
-- =========================
CREATE TABLE KhuVuc (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    LoaiHaiSan VARCHAR(100)
);

-- =========================
-- USER_AREA (many-to-many)
-- =========================
CREATE TABLE User_Area (
    User_ID INT,
    KhuVuc_ID INT,
    PRIMARY KEY (User_ID, KhuVuc_ID),
    CONSTRAINT fk_user_area_user
        FOREIGN KEY (User_ID) REFERENCES User(ID),
    CONSTRAINT fk_user_area_khuvuc
        FOREIGN KEY (KhuVuc_ID) REFERENCES KhuVuc(ID)
);

-- =========================
-- CONGTHUC
-- =========================
CREATE TABLE CongThuc (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    TiLeChoAn FLOAT,
    ThongSoMoiTruong TEXT
);

-- =========================
-- VUNUOI
-- =========================
CREATE TABLE VuNuoi (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    CongThuc_ID INT NOT NULL,
    CONSTRAINT fk_vunuoi_congthuc
        FOREIGN KEY (CongThuc_ID) REFERENCES CongThuc(ID)
);

-- =========================
-- AONUOI_TRAMBIEN
-- =========================
CREATE TABLE AoNuoi_TramBien (
    AoNuoi_ID INT PRIMARY KEY,
    KhuVuc_ID INT NOT NULL,
    DienTich FLOAT,
    TramBien_ID INT NOT NULL UNIQUE,
    TrangThaiCloud VARCHAR(50),
    CONSTRAINT fk_aonuoi_khuvuc
        FOREIGN KEY (KhuVuc_ID) REFERENCES KhuVuc(ID)
);

-- =========================
-- THIETBITAIBIEN
-- =========================
CREATE TABLE ThietBiTaiBien (
    ID INT AUTO_INCREMENT PRIMARY KEY,
    TramBien_ID INT NOT NULL,
    CONSTRAINT fk_tbtaibien_trambien
        FOREIGN KEY (TramBien_ID) REFERENCES AoNuoi_TramBien(TramBien_ID)
);

-- =========================
-- CAMBIEN
-- =========================
CREATE TABLE CamBien (
    ThietBiTaiBien_ID INT PRIMARY KEY,
    LoaiCamBien VARCHAR(100),
    CONSTRAINT fk_cambien_tb
        FOREIGN KEY (ThietBiTaiBien_ID) REFERENCES ThietBiTaiBien(ID)
);

-- =========================
-- THIETBIDIEUKHIEN
-- =========================
CREATE TABLE ThietBiDieuKhien (
    ThietBiTaiBien_ID INT PRIMARY KEY,
    LoaiThietBi VARCHAR(100),
    CONSTRAINT fk_tbdk_tb
        FOREIGN KEY (ThietBiTaiBien_ID) REFERENCES ThietBiTaiBien(ID)
);

-- =========================
-- GHICHEPCHOAN
-- =========================
CREATE TABLE GhiChepChoAn (
    EatTime DATETIME,
    VuNuoi_ID INT,
    ThietBiTaiBien_ID INT,
    MucDoThemAn FLOAT,
    BangChung TEXT,
    PRIMARY KEY (EatTime, VuNuoi_ID),
    CONSTRAINT fk_ghichep_vunuoi
        FOREIGN KEY (VuNuoi_ID) REFERENCES VuNuoi(ID),
    CONSTRAINT fk_ghichep_tbdk
        FOREIGN KEY (ThietBiTaiBien_ID) 
        REFERENCES ThietBiDieuKhien(ThietBiTaiBien_ID)
);

-- =========================
-- DULIEUQUANTRAC
-- =========================
CREATE TABLE DuLieuQuanTrac (
    ID INT,
    ThietBiTaiBien_ID INT,
    created_at DATETIME,
    value FLOAT,
    PRIMARY KEY (ID, ThietBiTaiBien_ID),
    CONSTRAINT fk_dulieu_cambien
        FOREIGN KEY (ThietBiTaiBien_ID) 
        REFERENCES CamBien(ThietBiTaiBien_ID)
);

-- =========================
-- AONUOI_CAMBIEN
-- =========================
CREATE TABLE AoNuoi_CamBien (
    AoNuoi_ID INT,
    ThietBiTaiBien_ID INT,
    min_value FLOAT,
    max_value FLOAT,
    PRIMARY KEY (AoNuoi_ID, ThietBiTaiBien_ID),
    CONSTRAINT fk_aonuoi_cb_aonuoi
        FOREIGN KEY (AoNuoi_ID) REFERENCES AoNuoi_TramBien(AoNuoi_ID),
    CONSTRAINT fk_aonuoi_cb_cambien
        FOREIGN KEY (ThietBiTaiBien_ID) 
        REFERENCES CamBien(ThietBiTaiBien_ID)
);

-- =========================
-- LICHTRINH
-- =========================
CREATE TABLE LichTrinh (
    start_time DATETIME,
    ThietBiTaiBien_ID INT,
    end_time DATETIME,
    PRIMARY KEY (start_time, ThietBiTaiBien_ID),
    CONSTRAINT fk_lichtrinh_tbdk
        FOREIGN KEY (ThietBiTaiBien_ID) 
        REFERENCES ThietBiDieuKhien(ThietBiTaiBien_ID)
);