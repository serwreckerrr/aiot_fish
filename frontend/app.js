// Cấu hình URL Backend
const API_URL = "http://127.0.0.1:5000/api";

// Biến lưu thông tin user đang đăng nhập
let currentUser = null;

// ==========================================
// 1. XỬ LÝ ĐĂNG NHẬP
// ==========================================
async function handleLogin() {
    const username = document.getElementById('username').value;
    const password = document.getElementById('password').value;
    const errorText = document.getElementById('login-error');

    try {
        const response = await fetch(`${API_URL}/auth/login`, {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ TenDangNhap: username, MatKhau: password })
        });

        const result = await response.json();

        if (response.ok) {
            // Đăng nhập thành công
            currentUser = result.user;
            
            // Đổi giao diện
            document.getElementById('login-page').style.display = 'none';
            document.getElementById('app-page').style.display = 'flex';
            
            // Hiển thị tên
            document.getElementById('user-info').innerHTML = `Xin chào, <b>${currentUser.TenDangNhap}</b> (Role: ${currentUser.Role_ID})`;
            
            // Tự động load dữ liệu trang Dashboard
            loadDashboard();
        } else {
            // Lỗi (sai pass, khóa tài khoản...)
            errorText.innerText = result.message;
            errorText.style.display = 'block';
        }
    } catch (error) {
        errorText.innerText = "Không thể kết nối đến Backend. Hãy chắc chắn Flask đang chạy!";
        errorText.style.display = 'block';
        console.error(error);
    }
}

function logout() {
    currentUser = null;
    document.getElementById('app-page').style.display = 'none';
    document.getElementById('login-page').style.display = 'flex';
    document.getElementById('login-error').style.display = 'none';
}

// ==========================================
// 2. CHUYỂN TAB (NAVIGATION)
// ==========================================
function showSection(sectionId) {
    // Ẩn tất cả section
    document.querySelectorAll('.section').forEach(sec => sec.classList.remove('active'));
    // Hiện section được chọn
    document.getElementById(sectionId).classList.add('active');

    // Đổi tiêu đề
    const title = sectionId === 'dashboard-section' ? 'Tổng quan hệ thống' : 'Quản lý Người dùng';
    document.getElementById('page-title').innerText = title;

    // Load data tương ứng
    if (sectionId === 'dashboard-section') loadDashboard();
    if (sectionId === 'user-section') loadUsers();
}

// ==========================================
// 3. LOAD DỮ LIỆU DASHBOARD
// ==========================================
async function loadDashboard() {
    try {
        const response = await fetch(`${API_URL}/dashboard/summary`);
        const data = await response.json();

        // Cập nhật các thẻ (Cards)
        document.getElementById('card-khuvuc').innerText = data.cards.khu_vuc;
        document.getElementById('card-vunuoi').innerText = data.cards.vu_nuoi;
        document.getElementById('card-aonuoi').innerText = data.cards.ao_nuoi;
        document.getElementById('card-canhbao').innerText = data.cards.canh_bao;

        // Cập nhật bảng Chi tiết khu vực
        const tbody = document.getElementById('khuvuc-table-body');
        tbody.innerHTML = ''; // Xóa dữ liệu cũ
        
        data.khuvuc_details.forEach(kv => {
            const tr = document.createElement('tr');
            
            // ĐÃ SỬA Ở ĐÂY: Dùng KhuVuc_ID thay cho TenKhuVuc
            tr.innerHTML = `
                <td>Khu vực ${kv.KhuVuc_ID || 'Không xác định'}</td>
                <td>${kv.LoaiHaiSan}</td>
                <td>${kv.so_ao} ao</td>
                <td>${kv.tong_dien_tich || 0} m2</td>
            `;
            tbody.appendChild(tr);
        });

    } catch (error) {
        console.error("Lỗi khi load Dashboard:", error);
    }
}

// ==========================================
// 4. LOAD DỮ LIỆU NGƯỜI DÙNG (KÈM PHÂN QUYỀN)
// ==========================================
async function loadUsers() {
    try {
        const response = await fetch(`${API_URL}/users`);
        const users = await response.json();

        const tbody = document.getElementById('user-table-body');
        tbody.innerHTML = ''; 
        
        users.forEach(u => {
            // Chuyển mảng khu vực thành chuỗi (VD: "Tôm sú, Cá tra")
            const areas = u.KhuVucQuanLy.map(k => k.LoaiHaiSan).join(', ');

            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>${u.ID}</td>
                <td>${u.TenDangNhap}</td>
                <td>${u.RoleName}</td>
                <td>${areas || '<i>Chưa phân quyền</i>'}</td>
            `;
            tbody.appendChild(tr);
        });
    } catch (error) {
        console.error("Lỗi khi load Users:", error);
    }
}