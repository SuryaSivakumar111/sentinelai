import React from 'react';
import { motion } from 'framer-motion';

interface ChatMessageProps {
  role: 'user' | 'assistant';
  message: string;
  type?: 'info' | 'success' | 'warning' | 'error';
  quickActions?: string[];
  onQuickAction?: (action: string) => void;
}

const ChatMessage: React.FC<ChatMessageProps> = ({
  role,
  message,
  type = 'info',
  quickActions = [],
  onQuickAction,
}) => {
  const isUser = role === 'user';

  // Parse markdown-style formatting
  const formatMessage = (text: string) => {
    // Split by code blocks
    const parts = text.split(/```([^`]+)```/g);
    
    return parts.map((part, index) => {
      // Code block
      if (index % 2 === 1) {
        return (
          <pre key={index} className="bg-black/40 rounded p-2 my-2 text-xs overflow-x-auto border border-purple/20">
            <code className="text-purple/80">{part}</code>
          </pre>
        );
      }
      
      // Regular text with inline formatting
      return (
        <span key={index}>
          {part.split('\n').map((line, lineIndex) => {
            // Bold text
            line = line.replace(/\*\*([^*]+)\*\*/g, '<strong class="text-purple">$1</strong>');
            
            return (
              <span key={lineIndex}>
                {lineIndex > 0 && <br />}
                <span dangerouslySetInnerHTML={{ __html: line }} />
              </span>
            );
          })}
        </span>
      );
    });
  };

  const getTypeStyles = () => {
    switch (type) {
      case 'success':
        return 'border-green-500/30 bg-green-500/5';
      case 'warning':
        return 'border-yellow-500/30 bg-yellow-500/5';
      case 'error':
        return 'border-red-500/30 bg-red-500/5';
      default:
        return 'border-purple/20 bg-navy-light/30';
    }
  };

  return (
    <motion.div
      initial={{ opacity: 0, y: 10 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.3 }}
      className={`flex ${isUser ? 'justify-end' : 'justify-start'} mb-4`}
    >
      <div className={`max-w-[85%] ${isUser ? 'ml-auto' : 'mr-auto'}`}>
        {/* Avatar & Name */}
        <div className={`flex items-center gap-2 mb-1 ${isUser ? 'flex-row-reverse' : 'flex-row'}`}>
          <div className={`w-6 h-6 rounded-full flex items-center justify-center text-xs ${
            isUser 
              ? 'bg-purple/20 text-purple' 
              : 'bg-gradient-to-br from-purple to-purple-dark text-white'
          }`}>
            {isUser ? '👤' : '🛡️'}
          </div>
          <span className="text-xs text-gray-400">
            {isUser ? 'You' : 'SentinelAI'}
          </span>
        </div>

        {/* Message Bubble */}
        <div
          className={`
            rounded-lg p-3 text-sm leading-relaxed
            ${isUser 
              ? 'bg-purple/10 border border-purple/30 text-white' 
              : `${getTypeStyles()} border`
            }
          `}
        >
          <div className="whitespace-pre-wrap">
            {formatMessage(message)}
          </div>

          {/* Quick Action Buttons */}
          {!isUser && quickActions.length > 0 && (
            <div className="flex flex-wrap gap-2 mt-3 pt-3 border-t border-white/10">
              {quickActions.map((action, index) => (
                <button
                  key={index}
                  onClick={() => onQuickAction?.(action)}
                  className="
                    px-3 py-1 text-xs rounded-full
                    bg-purple/10 hover:bg-purple/20
                    border border-purple/30 hover:border-purple/50
                    text-purple hover:text-white
                    transition-all duration-200
                  "
                >
                  {action}
                </button>
              ))}
            </div>
          )}
        </div>
      </div>
    </motion.div>
  );
};

export default ChatMessage;
