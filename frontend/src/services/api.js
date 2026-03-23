import axios from 'axios';

const API_BASE = '/api';

export const analyzeCode = async ({ code, language, mode = 'normal', user_id = 'demo-user' }) => {
  const response = await axios.post(`${API_BASE}/analyze`, { code, language, mode, user_id });
  return response.data;
};

export const getHistory = async (userId, limit = 20, offset = 0) => {
  const response = await axios.get(`${API_BASE}/history`, {
    params: { user_id: userId, limit, offset }
  });
  return response.data;
};

export const getSession = async (sessionId) => {
  const response = await axios.get(`${API_BASE}/session/${sessionId}`);
  return response.data;
};
