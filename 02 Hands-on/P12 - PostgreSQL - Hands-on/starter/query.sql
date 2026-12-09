
INSERT INTO mahasiswa (nim, nama)
VALUES ('124140034', 'Olivia');

INSERT INTO krs (mahasiswa_id, matkul_id, semester)
VALUES
(4, 1, 3),
(4, 2, 3),
(4, 3, 3);

SELECT * FROM krs;

SELECT
    m.nama AS nama_mahasiswa,
    mk.nama AS nama_matkul,
    mk.sks
FROM krs kr
JOIN mahasiswa m ON m.id = kr.mahasiswa_id
JOIN matkul mk ON mk.id = kr.matkul_id
WHERE kr.semester = 3;