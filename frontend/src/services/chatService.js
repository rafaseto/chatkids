import axios from 'axios'

const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8000'

const chatService = {
  async sendMessage(message, conversationHistory = []) {
    try {
      const response = await axios.post(`${API_BASE_URL}/api/chat/`, {
        message,
        conversation_history: conversationHistory
      })
      return response.data
    } catch (error) {
      console.error('Erro ao enviar mensagem:', error)
      throw error
    }
  }
}

export default chatService

