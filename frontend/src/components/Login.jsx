import React, { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';

const Login = () => {
    const [name, setName] = useState('');
    const [sbd, setSbd] = useState('');
    const navigate = useNavigate();

    const handleLogin = async (e) => {
        e.preventDefault();
        if (!name || !sbd) {
            alert("Vui lòng nhập đầy đủ thông tin!");
            return;
        }

        try {
            const response = await api.post('/api/users', { full_name: name, sbd: sbd });
            const user = response.data;

            localStorage.setItem("user_id", user.id);
            localStorage.setItem("ten", user.full_name);
            localStorage.setItem("sbd", user.sbd);

            navigate('/thi');
        } catch (error) {
            console.error("Login failed:", error);
            alert("Có lỗi xảy ra khi đăng nhập. Vui lòng thử lại.");
        }
    };

    return (
        <div className="flex items-center justify-center min-h-screen bg-gray-100">
            <div className="w-full max-w-md p-8 bg-white rounded-lg shadow-md">
                <h1 className="mb-6 text-2xl font-bold text-center text-gray-800">ĐĂNG NHẬP PHÒNG THI</h1>
                <form onSubmit={handleLogin} className="space-y-4">
                    <div>
                        <label className="block mb-1 text-sm font-medium text-gray-700">Họ và tên:</label>
                        <input
                            type="text"
                            value={name}
                            onChange={(e) => setName(e.target.value)}
                            className="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                            placeholder="Nhập họ tên"
                        />
                    </div>
                    <div>
                        <label className="block mb-1 text-sm font-medium text-gray-700">Số báo danh:</label>
                        <input
                            type="text"
                            value={sbd}
                            onChange={(e) => setSbd(e.target.value)}
                            className="w-full px-3 py-2 border rounded-md focus:outline-none focus:ring-2 focus:ring-blue-500"
                            placeholder="Nhập SBD"
                        />
                    </div>
                    <button
                        type="submit"
                        className="w-full py-2 font-bold text-white bg-blue-600 rounded-md hover:bg-blue-700 focus:outline-none focus:ring-2 focus:ring-blue-500"
                    >
                        Vào phòng thi
                    </button>
                </form>
            </div>
        </div>
    );
};

export default Login;
