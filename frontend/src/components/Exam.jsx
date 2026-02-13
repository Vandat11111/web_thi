import React, { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import api from '../api';

const Exam = () => {
    const navigate = useNavigate();
    const [user, setUser] = useState({ id: null, name: '', sbd: '' });
    const [timeLeft, setTimeLeft] = useState(10 * 60); // 10 minutes
    const [isSubmitted, setIsSubmitted] = useState(false);
    const [answers, setAnswers] = useState({});
    const [score, setScore] = useState(0);
    const [totalQuestions, setTotalQuestions] = useState(0);
    const [questions, setQuestions] = useState([]);
    const [loading, setLoading] = useState(true);

    useEffect(() => {
        const storedId = localStorage.getItem("user_id");
        const storedName = localStorage.getItem("ten");
        const storedSbd = localStorage.getItem("sbd");

        if (!storedId || !storedName || !storedSbd) {
            alert("Bạn chưa đăng nhập!");
            navigate('/');
        } else {
            setUser({ id: storedId, name: storedName, sbd: storedSbd });
            fetchQuestions();
        }
    }, [navigate]);

    const fetchQuestions = async () => {
        try {
            const response = await api.get('/api/questions');
            // Format response to match UI structure if needed, but endpoint returns list of objects
            const fetchedQuestions = response.data.map(q => ({
                id: q.id,
                question: q.content,
                options: [
                    { value: "A", text: q.option_a },
                    { value: "B", text: q.option_b },
                    { value: "C", text: q.option_c },
                    { value: "D", text: q.option_d }
                ]
            }));
            setQuestions(fetchedQuestions);
            setLoading(false);
        } catch (error) {
            console.error("Error fetching questions:", error);
            alert("Không thể tải câu hỏi.");
        }
    };

    useEffect(() => {
        if (loading) return;
        if (timeLeft > 0 && !isSubmitted) {
            const timerId = setInterval(() => {
                setTimeLeft(prev => prev - 1);
            }, 1000);
            return () => clearInterval(timerId);
        } else if (timeLeft === 0 && !isSubmitted) {
            handleSubmit();
        }
    }, [timeLeft, isSubmitted, loading]);

    const formatTime = (seconds) => {
        const mins = Math.floor(seconds / 60);
        const secs = seconds % 60;
        return `${mins < 10 ? '0' : ''}${mins}:${secs < 10 ? '0' : ''}${secs}`;
    };

    const handleOptionChange = (questionId, value) => {
        if (isSubmitted) return;
        setAnswers(prev => ({
            ...prev,
            [questionId]: value
        }));
    };

    const handleSubmit = async () => {
        if (isSubmitted) return;

        try {
            const response = await api.post('/api/submit', {
                user_id: user.id,
                answers: answers
            });

            setIsSubmitted(true);
            setScore(response.data.score);
            setTotalQuestions(response.data.total);

        } catch (error) {
            console.error("Error submitting exam:", error);
            alert("Lỗi khi nộp bài!");
        }
    };

    const handleLogout = () => {
        if (window.confirm("Bạn có chắc chắn muốn thoát không?")) {
            localStorage.clear();
            navigate('/');
        }
    };

    if (loading) {
        return <div className="text-center mt-10">Đang tải câu hỏi...</div>;
    }

    return (
        <div className="min-h-screen bg-gray-50 p-4">
            <div className="max-w-3xl mx-auto bg-white rounded-lg shadow-lg p-6">
                <div className="flex justify-between items-center mb-6 border-b pb-4">
                    <h2 className="text-xl font-bold text-blue-700" id="chaoThiSinh">
                        Xin chào: {user.name} (SBD: {user.sbd})
                    </h2>
                    <h2 className="text-xl font-bold text-red-600" id="dongHo">
                        Thời gian còn lại: {formatTime(timeLeft)}
                    </h2>
                </div>

                <div className="space-y-6">
                    {questions.map((q, index) => (
                        <div key={q.id} className="p-4 border rounded-lg bg-gray-50">
                            <p className="font-semibold text-lg mb-3">
                                <b>Câu {index + 1}:</b> {q.question}
                            </p>
                            <div className="space-y-2">
                                {q.options.map((opt) => (
                                    <label key={opt.value} className="flex items-center space-x-2 cursor-pointer">
                                        <input
                                            type="radio"
                                            name={q.id}
                                            value={opt.value}
                                            checked={answers[q.id] === opt.value}
                                            onChange={() => handleOptionChange(q.id, opt.value)}
                                            disabled={isSubmitted}
                                            className="w-4 h-4 text-blue-600"
                                        />
                                        <span className={`${isSubmitted ? 'text-gray-700' : ''}`}>
                                            {opt.value}. {opt.text}
                                        </span>
                                    </label>
                                ))}
                            </div>
                        </div>
                    ))}
                </div>

                <div className="mt-8 flex justify-between items-center border-t pt-6">
                    <div>
                        <button
                            onClick={handleSubmit}
                            disabled={isSubmitted}
                            className={`px-6 py-2 rounded-md font-bold text-white transition-colors ${isSubmitted ? 'bg-gray-400 cursor-not-allowed' : 'bg-green-600 hover:bg-green-700'}`}
                        >
                            Nộp bài
                        </button>
                        <button
                            onClick={handleLogout}
                            className="ml-4 px-6 py-2 bg-gray-500 hover:bg-gray-600 text-white rounded-md font-bold transition-colors"
                        >
                            Thoát
                        </button>
                    </div>
                    {isSubmitted && (
                        <h2 className="text-2xl font-bold text-blue-800" id="ketqua">
                            ĐÃ NỘP BÀI – Tổng điểm: {score}/{totalQuestions}
                        </h2>
                    )}
                </div>
            </div>
        </div>
    );
};

export default Exam;
