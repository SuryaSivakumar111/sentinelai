import React, { useState, useRef, useEffect } from 'react';
import { motion, AnimatePresence } from 'framer-motion';
import ChatMessage from './ChatMessage';
import { sendChatMessage } from '../api';

interface Message {
  role: 'user' | 'assistant';
  message: string;
  type?: 'info' | 'success' | 'warning' | 'error';
  quickActions?: string[];
}

interface ChatBotProps {
  isOpen: boolean;
  onClose: () => void;
}

const ChatBot: React.FC<ChatBotProps> = ({ isOpen, onClose }) => {
  const [messages, setMessages] = useState<Message[]>([
    {
      role: 'assistant',
      message: "👋 Hi! I'm your SentinelAI assistant. I can help you understand your AI governance metrics, explain concepts, and provide recommendations.\n\nTry asking:\n• What's my risk score?\n• Show me bias analysis\n• What is disparate impact?\n• How do I fix drift?",
      type: 'info',
    },
  ]);
  const [inputValue, setInputValue] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  // Auto-scroll to bottom when new messages arrive
  useEffect(() => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  }, [messages]);

  // Focus input when opened
  useEffect(() => {
    if (isOpen) {
      setTimeout(() => inputRef.current?.focus(), 100);
    }
  }, [isOpen]);

  const handleSend = async () => {
    if (!inputValue.trim() || isLoading) return;

    const userMessage = inputValue.trim();
    setInputValue('');

    // Add user message
    setMessages(prev => [...prev, { role: 'user', message: userMessage }]);

    // Get bot response
    setIsLoading(true);
    try {
      const response = await sendChatMessage(userMessage);
      
      setMessages(prev => [
        ...prev,
        {
          role: 'assistant',
          message: response.message,
          type: response.type || 'info',
          quickActions: response.quick_actions || [],
        },
      ]);
    } catch (error) {
      setMessages(prev => [
        ...prev,
        {
          role: 'assistant',
          message: '❌ Sorry, I encountered an error processing your request. Please try again.',
          type: 'error',
        },
      ]);
    } finally {
      setIsLoading(false);
    }
  };

  const handleQuickAction = (action: string) => {
    setInputValue(action);
    setTimeout(() => handleSend(), 100);
  };

  const handleKeyPress = (e: React.KeyboardEvent) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      handleSend();
    }
  };

  const quickStarters = [
    "What's my risk score?",
    "Show bias metrics",
    "Explain drift",
    "Get recommendations",
  ];

  return (
    <AnimatePresence>
      {isOpen && (
        <>
          {/* Backdrop */}
          <motion.div
            initial={{ opacity: 0 }}
            animate={{ opacity: 1 }}
            exit={{ opacity: 0 }}
            className="fixed inset-0 bg-black/50 backdrop-blur-sm z-40"
            onClick={onClose}
          />

          {/* Chat Window */}
          <motion.div
            initial={{ opacity: 0, scale: 0.9, y: 20 }}
            animate={{ opacity: 1, scale: 1, y: 0 }}
            exit={{ opacity: 0, scale: 0.9, y: 20 }}
            transition={{ type: 'spring', damping: 25, stiffness: 300 }}
            className="
              fixed bottom-20 right-6 w-[450px] h-[650px]
              bg-gradient-to-br from-navy via-navy-light to-navy
              border border-purple/30 rounded-2xl shadow-2xl
              flex flex-col overflow-hidden z-50
            "
            style={{
              boxShadow: '0 20px 60px rgba(168, 85, 247, 0.3), 0 0 100px rgba(168, 85, 247, 0.1)',
            }}
            onClick={(e) => e.stopPropagation()}
          >
            {/* Header */}
            <div className="
              flex items-center justify-between px-4 py-3
              bg-gradient-to-r from-purple/10 to-transparent
              border-b border-purple/20
            ">
              <div className="flex items-center gap-3">
                <motion.div 
                  className="w-10 h-10 rounded-full bg-gradient-to-br from-purple to-purple-dark flex items-center justify-center text-xl"
                  animate={{ scale: [1, 1.1, 1] }}
                  transition={{ duration: 2, repeat: Infinity }}
                  style={{
                    boxShadow: '0 0 20px rgba(168, 85, 247, 0.5)',
                  }}
                >
                  🛡️
                </motion.div>
                <div>
                  <h3 className="font-semibold text-white">SentinelAI Assistant</h3>
                  <p className="text-xs text-gray-400">Always here to help</p>
                </div>
              </div>
              <button
                onClick={onClose}
                className="
                  w-8 h-8 rounded-full
                  bg-white/5 hover:bg-white/10
                  border border-white/10 hover:border-white/20
                  text-white/60 hover:text-white
                  transition-all duration-200
                  flex items-center justify-center
                "
              >
                ✕
              </button>
            </div>

            {/* Messages Area */}
            <div className="flex-1 overflow-y-auto p-4 space-y-4 scrollbar-thin scrollbar-thumb-purple/20 scrollbar-track-transparent">
              {messages.map((msg, index) => (
                <ChatMessage
                  key={index}
                  role={msg.role}
                  message={msg.message}
                  type={msg.type}
                  quickActions={msg.quickActions}
                  onQuickAction={handleQuickAction}
                />
              ))}

              {/* Loading indicator */}
              {isLoading && (
                <div className="flex items-center gap-2 text-gray-400 text-sm">
                  <div className="flex gap-1">
                    <span className="w-2 h-2 bg-purple rounded-full animate-bounce" style={{ animationDelay: '0ms' }} />
                    <span className="w-2 h-2 bg-purple rounded-full animate-bounce" style={{ animationDelay: '150ms' }} />
                    <span className="w-2 h-2 bg-purple rounded-full animate-bounce" style={{ animationDelay: '300ms' }} />
                  </div>
                  <span>Thinking...</span>
                </div>
              )}

              <div ref={messagesEndRef} />
            </div>

            {/* Quick Starters (only show when no user messages) */}
            {messages.filter(m => m.role === 'user').length === 0 && (
              <div className="px-4 pb-2">
                <p className="text-xs text-gray-400 mb-2">Quick starters:</p>
                <div className="flex flex-wrap gap-2">
                  {quickStarters.map((starter, index) => (
                    <button
                      key={index}
                      onClick={() => handleQuickAction(starter)}
                      className="
                        px-3 py-1 text-xs rounded-full
                        bg-white/5 hover:bg-purple/10
                        border border-white/10 hover:border-purple/30
                        text-gray-400 hover:text-purple
                        transition-all duration-200
                      "
                    >
                      {starter}
                    </button>
                  ))}
                </div>
              </div>
            )}

            {/* Input Area */}
            <div className="border-t border-purple/20 p-4 bg-black/20">
              <div className="flex gap-2">
                <input
                  ref={inputRef}
                  type="text"
                  value={inputValue}
                  onChange={(e) => setInputValue(e.target.value)}
                  onKeyPress={handleKeyPress}
                  placeholder="Ask me anything..."
                  disabled={isLoading}
                  className="
                    flex-1 px-4 py-2 rounded-lg
                    bg-white/5 border border-white/10
                    focus:border-purple/50 focus:bg-white/10
                    text-white placeholder-gray-500
                    outline-none transition-all duration-200
                    disabled:opacity-50 disabled:cursor-not-allowed
                  "
                />
                <button
                  onClick={handleSend}
                  disabled={!inputValue.trim() || isLoading}
                  className="
                    px-4 py-2 rounded-lg
                    text-white font-semibold
                    disabled:opacity-50 disabled:cursor-not-allowed
                    transition-all duration-200
                    flex items-center gap-2
                  "
                  style={{
                    background: 'linear-gradient(135deg, #A855F7 0%, #7C3AED 100%)',
                    boxShadow: '0 0 20px rgba(168, 85, 247, 0.6), 0 0 40px rgba(168, 85, 247, 0.3)',
                  }}
                >
                  <span>Send</span>
                  <motion.span
                    animate={{ x: [0, 3, 0] }}
                    transition={{ duration: 1.5, repeat: Infinity }}
                  >
                    →
                  </motion.span>
                </button>
              </div>
              <p className="text-xs text-gray-500 mt-2">
                Press Enter to send • Shift+Enter for new line
              </p>
            </div>
          </motion.div>
        </>
      )}
    </AnimatePresence>
  );
};

export default ChatBot;
