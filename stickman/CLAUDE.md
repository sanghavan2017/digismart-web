# Kênh hài stickman tiếng Việt (ẩn danh)

Video dọc 9:16 (1080x1920), 15-25 giây, đăng Facebook Reels + TikTok.
**Không tự đăng.** Xong việc = chủ kênh duyệt video.

## Quy trình (dừng chờ duyệt ở bước 2)
1. Kiểm tra máy (VieNeu-TTS, ffmpeg).
2. Viết kịch bản JSON trong `scripts/` -> DỪNG, chờ duyệt.
3. Sau duyệt: tạo giọng từng câu (`voices/`), vẽ cảnh bằng code (`scenes/`, miệng mở theo âm lượng), ghép phụ đề bằng ffmpeg, xuất mp4 vào `out/`.
4. Tự kiểm trước khi báo xong: dài >= 15s, phụ đề không bị che/sai chính tả, tiếng khớp hình, không nhạc có bản quyền. Nêu rõ phần chưa đạt.

## Công thức kịch bản
- 0-2s hook (chữ lớn + thoại đầu); 2-8s dựng tình huống; 8-15s leo thang; 15-20s câu chốt ví von bất ngờ (tối đa 15 chữ); 20-25s phản ứng cận mặt.
- 60-80 chữ thoại, 6-8 cảnh, mỗi câu tối đa 12 chữ.
- Phụ đề chữ lớn, mỗi cụm 3-5 chữ, nhấn 1 từ khóa.

## Nhân vật (vẽ bằng code: đầu tròn, nét đen dày) - xem `characters/characters.json`
- Bố Tâm: lý sự, hay ví von bằng đồ vật, nói chậm. Áo xanh dương, cà vạt lệch.
- Mẹ Hà: thực tế, nói nhanh, nóng nhưng thương. Áo đỏ, búi tóc.
- Bé Bin (6 tuổi): hỏi thẳng, câu ngây thơ chốt hạ. Áo vàng, chỏm tóc, dép.

## Ràng buộc
- Không dùng công cụ AI trả phí. Ngân sách công cụ < 500k/tháng.
- Không nhắc thương hiệu hay doanh nghiệp nào của chủ kênh.
- Không chính trị, tôn giáo, vùng miền.
- Không dùng nhạc có bản quyền: âm thanh phụ (chuông cửa, ting...) tự tổng hợp bằng code.

## Kiểm kịch bản
`python3 stickman/tools/validate_script.py stickman/scripts/*.json`
