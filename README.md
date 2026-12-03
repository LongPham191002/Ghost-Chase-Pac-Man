# 👻 GHOST CHASE – ARCADE AI

### Trò chơi mê cung Pac-Man tích hợp trí tuệ nhân tạo đa tác tử

<p align="center">
  **COLLECT THE FOOD. SURVIVE THE MAZE. OUTSMART THE GHOSTS!**
</p>

Ghost Chase là dự án trò chơi mê cung lấy cảm hứng từ Pac-Man cổ điển, được phát triển bằng **Python** và thư viện **Pygame**. Dự án kết hợp trải nghiệm điều khiển nhân vật với các chiến lược trí tuệ nhân tạo, bao gồm **Minimax, Alpha-Beta Pruning và Expectimax**.

Mục tiêu của dự án là xây dựng một môi trường trò chơi đa tác tử, trong đó các thuật toán AI có thể đưa ra quyết định dựa trên tìm kiếm đối kháng, đánh giá trạng thái và xác suất của các hành động.

---

## 📌 MỤC LỤC

- [1. Giới thiệu dự án](#-1-giới-thiệu-dự-án)
- [2. Tính năng chính](#-2-tính-năng-chính)
- [3. Công nghệ sử dụng](#-3-công-nghệ-sử-dụng)
- [4. Yêu cầu hệ thống](#-4-yêu-cầu-hệ-thống)
- [5. Cài đặt dự án](#-5-cài-đặt-dự-án)
- [6. Khởi chạy trò chơi](#-6-khởi-chạy-trò-chơi)
- [7. Hướng dẫn chơi](#-7-hướng-dẫn-chơi)
- [8. Các chế độ chơi](#-8-các-chế-độ-chơi)
- [9. Luật chơi và tính điểm](#-9-luật-chơi-và-tính-điểm)
- [10. Hệ thống âm thanh](#-10-hệ-thống-âm-thanh)
- [11. Cấu trúc thư mục](#-11-cấu-trúc-thư-mục)
- [12. Các thuật toán trí tuệ nhân tạo](#-12-các-thuật-toán-trí-tuệ-nhân-tạo)
- [13. Chạy thực nghiệm và đánh giá](#-13-chạy-thực-nghiệm-và-đánh-giá)
- [14. Khắc phục sự cố](#-14-khắc-phục-sự-cố)
- [15. Thông tin dự án](#-15-thông-tin-dự-án)

---

## 🎮 1. Giới thiệu dự án

Ghost Chase là trò chơi mê cung, trong đó người chơi điều khiển Pac-Man di chuyển để thu thập thức ăn và tránh sự truy đuổi của các Ghost.

Trò chơi được xây dựng trên nền tảng Python với giao diện đồ họa Pygame. Điểm nổi bật của dự án là tích hợp nhiều phương pháp trí tuệ nhân tạo nhằm mô phỏng hành vi của Ghost hoặc tự động điều khiển Pac-Man.

### Mục tiêu nghiên cứu

Dự án tập trung vào các nội dung:

- Trí tuệ nhân tạo đa tác tử (Multi-Agent Artificial Intelligence).
- Tìm kiếm đối kháng (Adversarial Search).
- Thuật toán Minimax.
- Cắt tỉa Alpha-Beta (Alpha-Beta Pruning).
- Tìm kiếm Expectimax.
- Đánh giá trạng thái trò chơi (Heuristic Evaluation).
- Mô hình hóa hành vi ngẫu nhiên và có chiến lược của tác tử.

### Thông tin tổng quan

| Thành phần | Mô tả |
|---|---|
| Tên dự án | Ghost Chase – Arcade AI |
| Thể loại | Maze Arcade Game |
| Ngôn ngữ | Python |
| Thư viện đồ họa | Pygame |
| Kích thước bản đồ | 10 × 10 |
| Mô hình AI | Multi-Agent Search |
| Thuật toán | Minimax, Alpha-Beta, Expectimax |

---

## ✨ 2. Tính năng chính

Ghost Chase cung cấp các tính năng chính sau:

### Gameplay

- Bản đồ mê cung kích thước 10 × 10.
- Nhân vật Pac-Man và các Ghost.
- Hệ thống tường, thức ăn và vật phẩm Power-up.
- Di chuyển nhân vật theo từng ô trên bản đồ.
- Theo dõi điểm số và số lượt di chuyển.
- Hiển thị số lượng thức ăn còn lại.
- Kiểm tra trạng thái thắng hoặc thua.
- Chức năng chơi lại và quay về menu chính.

### Artificial Intelligence

- Ghost truy đuổi Pac-Man bằng chiến lược tìm đường.
- Ghost di chuyển theo hành vi ngẫu nhiên.
- Minimax cho tìm kiếm đối kháng.
- Alpha-Beta Pruning để tối ưu tìm kiếm.
- Expectimax cho môi trường có yếu tố xác suất.
- Hàm đánh giá trạng thái dựa trên các yếu tố của trò chơi.

### Giao diện và âm thanh

- Giao diện đồ họa theo phong cách arcade.
- Menu chính và màn hình hướng dẫn.
- Nhiều chế độ chơi để lựa chọn.
- Nhạc nền riêng cho menu và khi chơi.
- Hiệu ứng âm thanh cho các hành động trong trò chơi.

### Thực nghiệm

- Chạy nhiều tập thực nghiệm tự động.
- So sánh ba thuật toán AI.
- Kiểm tra trong hai môi trường Ghost: CHASE và RANDOM.
- Lưu kết quả dưới định dạng CSV.

---

## 🛠️ 3. Công nghệ sử dụng

| Công nghệ | Vai trò |
|---|---|
| Python | Ngôn ngữ lập trình chính |
| Pygame | Xây dựng giao diện và trò chơi |
| BFS | Tìm đường đi ngắn nhất |
| Minimax | Tìm kiếm đối kháng |
| Alpha-Beta | Tối ưu hóa tìm kiếm Minimax |
| Expectimax | Tìm kiếm trong môi trường ngẫu nhiên |
| CSV | Lưu trữ dữ liệu thực nghiệm |

---

## 💻 4. Yêu cầu hệ thống

### Cấu hình phần mềm

| Thành phần | Yêu cầu |
|---|---|
| Hệ điều hành | macOS, Windows hoặc Linux |
| Python | Python 3.9 trở lên được khuyến nghị |
| Pygame | 2.6.1 |
| RAM | Khuyến nghị tối thiểu 4 GB |
| Thiết bị âm thanh | Không bắt buộc |

### Môi trường phát triển

Dự án đã được phát triển và kiểm tra trong môi trường:

- Python 3.9.6.
- Pygame 2.6.1.
- Virtual Environment (venv).

---

## 📦 5. Cài đặt dự án

### Bước 1: Lấy mã nguồn dự án

Nếu dự án được lưu trên GitHub:

```bash
git clone <YOUR_REPOSITORY_URL>
```

Sau đó di chuyển vào thư mục dự án:

```bash
cd GHOST-CHASE-AI
```

Nếu bạn đã có mã nguồn trên máy tính, hãy mở Terminal tại thư mục gốc chứa file `main.py`.

### Bước 2: Tạo môi trường ảo

**macOS / Linux**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

Nếu dự án đã có thư mục `venv` và môi trường hoạt động bình thường, bạn chỉ cần kích hoạt môi trường hiện tại.

### Bước 3: Cài đặt thư viện

```bash
python -m pip install --upgrade pip
python -m pip install pygame==2.6.1
```

### Bước 4: Kiểm tra cài đặt

```bash
python -c "import pygame; print(pygame.version.ver)"
```

Nếu Terminal hiển thị phiên bản Pygame, quá trình cài đặt thư viện đã thành công.

---

## 🚀 6. Khởi chạy trò chơi

Đảm bảo Terminal đang ở thư mục gốc của dự án và môi trường ảo đã được kích hoạt.

Chạy lệnh:

```bash
python main.py
```

Cửa sổ trò chơi Ghost Chase sẽ xuất hiện.

Tại màn hình chính, chọn **PLAY GAME** để bắt đầu và lựa chọn chế độ chơi mong muốn.

Để thoát trò chơi, chọn **EXIT GAME** tại menu chính hoặc đóng cửa sổ ứng dụng.

---

## 🕹️ 7. Hướng dẫn chơi

### 7.1. Menu chính

Màn hình chính cung cấp các lựa chọn:

| Nút | Chức năng |
|---|---|
| PLAY GAME | Bắt đầu và lựa chọn chế độ chơi |
| HOW TO PLAY | Xem hướng dẫn và luật chơi |
| EXIT GAME | Thoát khỏi trò chơi |

### 7.2. Điều khiển Pac-Man

Người chơi sử dụng bàn phím để điều khiển nhân vật.

| Phím | Chức năng |
|---|---|
| ↑ | Di chuyển lên |
| ↓ | Di chuyển xuống |
| ← | Di chuyển sang trái |
| → | Di chuyển sang phải |
| W | Di chuyển lên |
| S | Di chuyển xuống |
| A | Di chuyển sang trái |
| D | Di chuyển sang phải |
| ESC | Quay về menu chính |

Pac-Man di chuyển từng ô trong mê cung. Những hướng di chuyển bị tường chặn sẽ không được thực hiện.

Trong chế độ **EXPECTIMAX AUTO**, Pac-Man được điều khiển tự động bởi AI.

### 7.3. Thông tin hiển thị trong trò chơi

| Thông tin | Ý nghĩa |
|---|---|
| SCORE | Điểm số hiện tại |
| TURN | Số lượt đã thực hiện |
| FOOD LEFT | Số lượng thức ăn còn lại |
| GAME STATUS | Trạng thái trò chơi |
| POWER ACTIVE | Trạng thái hiệu lực của Power-up |

### 7.4. Các nút chức năng

- **RESTART:** Khởi động lại ván chơi hiện tại.
- **MAIN MENU:** Quay về màn hình chính.
- **PLAY AGAIN:** Bắt đầu ván chơi mới sau khi kết thúc.

### 7.5. Màn hình kết thúc

Khi trò chơi kết thúc, hệ thống hiển thị trạng thái thắng hoặc thua cùng thông tin kết quả.

Người chơi có thể chọn:

- **PLAY AGAIN** để chơi lại cùng chế độ.
- **MAIN MENU** để quay về menu chính.

---

## 👾 8. Các chế độ chơi

Ghost Chase cung cấp năm chế độ chơi chính.

| Chế độ | Điều khiển Pac-Man | Hành vi Ghost |
|---|---|---|
| CHASE | Người chơi | Ghost truy đuổi theo đường đi ngắn nhất |
| RANDOM | Người chơi | Ghost lựa chọn ngẫu nhiên các hướng đi hợp lệ |
| MINIMAX | Người chơi | Ghost sử dụng thuật toán Minimax |
| ALPHA-BETA | Người chơi | Ghost sử dụng Minimax kết hợp cắt tỉa Alpha-Beta |
| EXPECTIMAX AUTO | AI | Expectimax tự động điều khiển Pac-Man, Ghost hoạt động theo mô hình ngẫu nhiên |

### 8.1. CHASE – Chế độ truy đuổi

Trong chế độ này, Ghost sử dụng chiến lược tìm đường ngắn nhất để tiến về phía Pac-Man.

Người chơi cần quan sát vị trí Ghost và lựa chọn hướng di chuyển phù hợp để tránh bị bắt.

### 8.2. RANDOM – Chế độ ngẫu nhiên

Ghost lựa chọn ngẫu nhiên một trong các hướng di chuyển hợp lệ.

Chế độ này mô phỏng một đối thủ có hành vi không xác định trước.

### 8.3. MINIMAX – Chế độ tìm kiếm đối kháng

Ghost sử dụng thuật toán Minimax để lựa chọn hành động dựa trên việc đánh giá các trạng thái có thể xảy ra trong tương lai.

Thuật toán giả định các tác tử đưa ra quyết định có tính đối kháng và tìm kiếm phương án tối ưu theo mô hình trò chơi.

### 8.4. ALPHA-BETA – Chế độ tìm kiếm có cắt tỉa

Alpha-Beta là phương pháp cải tiến quá trình tìm kiếm Minimax.

Thuật toán sử dụng hai giá trị Alpha và Beta để loại bỏ những nhánh tìm kiếm không cần thiết, từ đó giảm số lượng trạng thái phải đánh giá.

### 8.5. EXPECTIMAX AUTO – Chế độ AI tự động

Đây là chế độ AI tự động điều khiển Pac-Man.

Expectimax đánh giá các hành động dựa trên những kết quả có thể xảy ra và xác suất của chúng.

Khác với Minimax, Expectimax mô hình hóa đối thủ có hành vi ngẫu nhiên thông qua các nút xác suất (Chance Nodes).

Người chơi có thể quan sát cách AI lựa chọn hướng đi, thu thập thức ăn và tránh Ghost.

---

## 🏆 9. Luật chơi và tính điểm

### 9.1. Mục tiêu

Người chơi cần điều khiển Pac-Man thu thập toàn bộ thức ăn trên bản đồ và tránh bị Ghost bắt.

### 9.2. Cách tính điểm

| Hành động | Điểm |
|---|---:|
| Thu thập một thức ăn | +10 |

### 9.3. Điều kiện chiến thắng

- Pac-Man thu thập toàn bộ thức ăn trên bản đồ.
- Hệ thống xác định trạng thái trò chơi là `WON`.

### 9.4. Điều kiện thất bại

- Pac-Man bị Ghost bắt theo luật va chạm của trò chơi.
- Hệ thống xác định trạng thái trò chơi là `LOST`.

### 9.5. Power-up

Power-up là vật phẩm hỗ trợ Pac-Man trong quá trình di chuyển.

Khi thu thập vật phẩm này, Pac-Man được áp dụng hiệu ứng bảo vệ tạm thời theo cơ chế được triển khai trong Game Engine.

**Lưu ý:** Thời gian hiệu lực Power-up và trình tự xử lý va chạm được quy định trong `game/engine.py`.

---

## 🔊 10. Hệ thống âm thanh

Ghost Chase tích hợp hệ thống quản lý âm thanh thông qua file `audio_manager.py`.

Hệ thống hỗ trợ nhạc nền và các hiệu ứng âm thanh theo từng sự kiện trong trò chơi.

### 10.1. Danh sách âm thanh

| Tên file | Chức năng |
|---|---|
| `menu_music.wav` | Nhạc nền menu |
| `game_music.wav` | Nhạc nền khi chơi |
| `click.wav` | Âm thanh khi nhấn nút |
| `start.wav` | Âm thanh bắt đầu ván chơi |
| `eat.wav` | Âm thanh thu thập thức ăn |
| `powerup.wav` | Âm thanh thu thập Power-up |
| `victory.wav` | Âm thanh chiến thắng |
| `game_over.wav` | Âm thanh khi thua cuộc |

### 10.2. Cấu trúc thư mục âm thanh

Các file âm thanh được đặt trong thư mục:

```text
assets/
└── audio/
    ├── menu_music.wav
    ├── game_music.wav
    ├── click.wav
    ├── start.wav
    ├── eat.wav
    ├── powerup.wav
    ├── victory.wav
    └── game_over.wav
```

Hệ thống cũng hỗ trợ định dạng OGG cho nhạc nền nếu có.

Nếu không tìm thấy file âm thanh hoặc thiết bị phát âm thanh không khả dụng, trò chơi vẫn có thể tiếp tục hoạt động mà không có tiếng.

---

## 📁 11. Cấu trúc thư mục

Cấu trúc chính của dự án Ghost Chase:

```text
GHOST-CHASE-AI/
│
├── ai/
│   ├── __init__.py
│   ├── ghost_policy.py
│   ├── evaluation.py
│   ├── minimax.py
│   ├── alphabeta.py
│   ├── expectimax.py
│   └── search_utils.py
│
├── assets/
│   └── audio/
│       ├── menu_music.wav
│       ├── game_music.wav
│       ├── click.wav
│       ├── start.wav
│       ├── eat.wav
│       ├── powerup.wav
│       ├── victory.wav
│       └── game_over.wav
│
├── experiments/
│   ├── __init__.py
│   ├── run_experiments.py
│   ├── run_all_experiments.py
│   ├── all_algorithms_results.csv
│   └── all_algorithms_summary.csv
│
├── game/
│   ├── __init__.py
│   ├── board.py
│   ├── engine.py
│   └── renderer.py
│
├── visualization/
│   └── ...
│
├── audio_manager.py
├── main.py
└── README.md
```

### Chức năng các thành phần

| Thành phần | Vai trò |
|---|---|
| `main.py` | Điểm khởi chạy chương trình, quản lý menu và điều phối trò chơi |
| `game/board.py` | Khởi tạo bản đồ và cấu trúc mê cung |
| `game/engine.py` | Quản lý trạng thái, lượt chơi, di chuyển và luật trò chơi |
| `game/renderer.py` | Hiển thị giao diện đồ họa |
| `ai/ghost_policy.py` | Các chiến lược di chuyển của Ghost |
| `ai/minimax.py` | Cài đặt thuật toán Minimax |
| `ai/alphabeta.py` | Cài đặt thuật toán Alpha-Beta |
| `ai/expectimax.py` | Cài đặt thuật toán Expectimax |
| `ai/evaluation.py` | Hàm đánh giá trạng thái |
| `ai/search_utils.py` | Các hàm hỗ trợ lịch sử tìm kiếm và hạn chế lặp |
| `audio_manager.py` | Quản lý nhạc nền và hiệu ứng âm thanh |
| `experiments/` | Các chương trình thực nghiệm và dữ liệu kết quả |
| `visualization/` | Các thành phần trực quan hóa |

---

## 🧠 12. Các thuật toán trí tuệ nhân tạo

Dự án triển khai ba thuật toán tìm kiếm chính: Minimax, Alpha-Beta Pruning và Expectimax.

### 12.1. Minimax

Minimax là thuật toán tìm kiếm đối kháng được sử dụng trong các trò chơi có nhiều tác tử với mục tiêu đối lập.

Thuật toán xây dựng cây tìm kiếm gồm các nút quyết định của các tác tử và đánh giá những trạng thái có thể xảy ra.

Minimax lựa chọn hành động dựa trên giả định rằng đối thủ cũng đưa ra quyết định tối ưu.

**Đặc điểm:**

- Mô hình hóa các tác tử có mục tiêu đối lập.
- Tìm kiếm các hành động có thể xảy ra trong tương lai.
- Sử dụng hàm đánh giá trạng thái để lựa chọn hành động.

### 12.2. Alpha-Beta Pruning

Alpha-Beta là kỹ thuật tối ưu hóa thuật toán Minimax.

Thuật toán sử dụng hai giới hạn:

- **Alpha:** Giá trị tốt nhất mà nút MAX đã tìm được.
- **Beta:** Giá trị tốt nhất mà nút MIN đã tìm được.

Khi phát hiện một nhánh không thể ảnh hưởng đến kết quả cuối cùng, thuật toán sẽ loại bỏ nhánh đó khỏi quá trình tìm kiếm.

Mục tiêu là giảm số lượng nút phải duyệt mà vẫn giữ nguyên kết quả Minimax trong cùng cây tìm kiếm và điều kiện đánh giá.

### 12.3. Expectimax

Expectimax được sử dụng trong môi trường có yếu tố ngẫu nhiên.

Thuật toán sử dụng hai loại nút chính:

- **Decision Node:** Nút ra quyết định.
- **Chance Node:** Nút xác suất.

Giá trị của một nút xác suất được tính bằng tổng giá trị các trạng thái có thể xảy ra nhân với xác suất tương ứng.

Công thức:

\[
V(s)=\sum_i P(s_i)V(s_i)
\]

Trong đó:

- \(P(s_i)\): Xác suất xảy ra trạng thái \(s_i\).
- \(V(s_i)\): Giá trị đánh giá của trạng thái \(s_i\).

Trong mô hình Ghost ngẫu nhiên, các hành động hợp lệ được xem xét theo xác suất của chúng.

### 12.4. Các tiêu chí đánh giá trạng thái

Hàm đánh giá trạng thái của dự án xem xét:

- Khoảng cách từ Pac-Man đến thức ăn gần nhất.
- Khoảng cách giữa Pac-Man và Ghost.
- Số lượng thức ăn còn lại.
- Vị trí và trạng thái Power-up.
- Hạn chế việc di chuyển lặp lại nhiều lần.

Những yếu tố này giúp AI đánh giá mức độ an toàn và hiệu quả của các hành động.

---

## 📊 13. Chạy thực nghiệm và đánh giá

Dự án cung cấp chương trình thực nghiệm để so sánh các thuật toán AI trong những điều kiện Ghost khác nhau.

### 13.1. Chạy thực nghiệm

Từ thư mục gốc của dự án, chạy:

```bash
python experiments/run_all_experiments.py
```

### 13.2. Chạy 30 tập cho mỗi cấu hình

```bash
python experiments/run_all_experiments.py 30
```

Chương trình thực nghiệm đánh giá ba thuật toán:

- MINIMAX.
- ALPHA-BETA.
- EXPECTIMAX.

Trong hai môi trường Ghost:

- CHASE.
- RANDOM.

Với 30 tập cho mỗi cấu hình, chương trình thực hiện tổng cộng 180 tập thực nghiệm.

### 13.3. Các chỉ số đánh giá

| Chỉ số | Ý nghĩa |
|---|---|
| Win Rate | Tỷ lệ chiến thắng |
| Average Score | Điểm số trung bình |
| Average Turns | Số lượt trung bình |
| Average Decision Time | Thời gian ra quyết định trung bình |

### 13.4. Dữ liệu đầu ra

Kết quả được lưu tại:

```text
experiments/
├── all_algorithms_results.csv
└── all_algorithms_summary.csv
```

- `all_algorithms_results.csv`: Dữ liệu kết quả chi tiết của các tập thực nghiệm.
- `all_algorithms_summary.csv`: Bảng tổng hợp kết quả theo thuật toán và hành vi Ghost.

**Lưu ý:** Khi chạy thực nghiệm mới, các file CSV kết quả hiện tại có thể bị ghi đè. Hãy sao lưu dữ liệu cũ nếu cần lưu giữ kết quả.

---

## 🔧 14. Khắc phục sự cố

### 14.1. Không tìm thấy Pygame

Thông báo lỗi:

```text
ModuleNotFoundError: No module named 'pygame'
```

Cách khắc phục:

```bash
source venv/bin/activate
python -m pip install pygame==2.6.1
```

Trên Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
python -m pip install pygame==2.6.1
```

### 14.2. Không tìm thấy module trong dự án

Kiểm tra:

1. Đã kích hoạt môi trường ảo chưa.
2. Terminal có đang ở thư mục gốc dự án không.
3. Các file Python có nằm đúng vị trí không.

Luôn chạy chương trình từ thư mục chứa `main.py`.

### 14.3. Trò chơi không phát nhạc

Kiểm tra thư mục âm thanh:

```bash
ls -lh assets/audio
```

Kiểm tra hệ thống âm thanh Pygame:

```bash
python -c "import pygame; pygame.init(); print(pygame.mixer.get_init()); pygame.quit()"
```

Đồng thời kiểm tra âm lượng hệ thống và thiết bị đầu ra âm thanh.

### 14.4. Cửa sổ trò chơi tự đóng

Chạy trò chơi từ Terminal:

```bash
python main.py
```

Quan sát thông báo lỗi (Traceback) để xác định nguyên nhân.

### 14.5. Trò chơi hoạt động chậm

Một số nguyên nhân có thể bao gồm:

- Độ sâu tìm kiếm AI lớn.
- Máy tính đang chạy nhiều chương trình.
- Quá trình thực nghiệm đang thực hiện nhiều tập liên tiếp.

Hãy kiểm tra cấu hình tìm kiếm và tài nguyên hệ thống.

---

## 👨‍💻 15. Thông tin dự án

| Thông tin | Nội dung |
|---|---|
| Tên dự án | Ghost Chase – Arcade AI |
| Tác giả | Phạm Hoàng Long, Trần Ngọc Dương |
| Trường | Trường Đại học Hoa Sen |
| Học phần | Artificial Intelligence |
| Giảng viên hướng dẫn | Trung Phan |
| Ngôn ngữ lập trình | Python |
| Thư viện đồ họa | Pygame |
| Phiên bản dự án | 1.0 |

### Các thuật toán được sử dụng

- Minimax.
- Alpha-Beta Pruning.
- Expectimax.
- Breadth-First Search (BFS).

### Giấy phép

Giấy phép sử dụng dự án hiện chưa được xác định.

Nếu dự án được phát hành công khai trên GitHub, hãy bổ sung file `LICENSE` và lựa chọn giấy phép phù hợp.

---

## ⚡ KHỞI CHẠY NHANH

Nếu bạn đã cài đặt đầy đủ môi trường và thư viện, hãy thực hiện các lệnh sau:

**macOS / Linux**

```bash
cd "/path/to/GHOST-CHASE-AI"
source venv/bin/activate
python main.py
```

**Windows PowerShell**

```powershell
cd "path\to\GHOST-CHASE-AI"
.\venv\Scripts\Activate.ps1
python main.py
```

---

<p align="center">

  **GHOST CHASE – COLLECT THE FOOD. SURVIVE THE MAZE. OUTSMART THE GHOSTS!**

  *Cảm ơn bạn đã trải nghiệm Ghost Chase – Arcade AI.*

</p>