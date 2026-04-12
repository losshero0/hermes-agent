#!/usr/bin/env python3
"""Standalone DingTalk bot test - receives messages and replies."""
import os
import json
import asyncio
import logging
import ssl
import certifi
import traceback

# Force no proxy
os.environ['NO_PROXY'] = '*'
os.environ['no_proxy'] = '*'
os.environ['HTTP_PROXY'] = ''
os.environ['HTTPS_PROXY'] = ''
os.environ['http_proxy'] = ''
os.environ['https_proxy'] = ''
os.environ['SSL_CERT_FILE'] = certifi.where()

import dingtalk_stream
import httpx

logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s %(name)s %(levelname)s %(message)s'
)
logger = logging.getLogger('test_bot')

CLIENT_ID = 'dinga6tlpv0vfr5ixptk'
CLIENT_SECRET = 'xeffa7MBzNq07u5pnrTWftkhPIIwRKVdH9zAk-V96xYi9vyPXFDV6y2GCVK7wjNr'


class TestBotHandler(dingtalk_stream.ChatbotHandler):
    """Simple echo bot handler."""
    
    def __init__(self):
        super().__init__()
        self.http_client = httpx.Client(timeout=15.0)
    
    def process(self, message):
        try:
            # Debug: print all attributes
            print(f"\n{'='*60}")
            print(f"MESSAGE RECEIVED!")
            print(f"  Type: {type(message).__name__}")
            print(f"  Dir: {[attr for attr in dir(message) if not attr.startswith('_')]}")
            print(f"  Text: {getattr(message, 'text', 'N/A')}")
            print(f"  SenderNick: {getattr(message, 'sender_nick', 'N/A')}")
            print(f"  SenderId: {getattr(message, 'sender_id', 'N/A')}")
            print(f"  SenderStaffId: {getattr(message, 'sender_staff_id', 'N/A')}")
            print(f"  ConversationId: {getattr(message, 'conversation_id', 'N/A')}")
            print(f"  SessionWebhook: {getattr(message, 'session_webhook', 'N/A')[:50] if getattr(message, 'session_webhook', None) else 'N/A'}")
            print(f"  Raw: {message}")
            print(f"{'='*60}\n")
            
            logger.info("=" * 60)
            logger.info("MESSAGE RECEIVED!")
            logger.info("  Content: %s", content)
            logger.info("  Sender: %s (ID: %s)", sender, sender_id)
            logger.info("  ConversationID: %s", conversation_id)
            logger.info("  Webhook: %s", webhook[:80] if webhook else 'NONE')
            logger.info("=" * 60)
            
            # Try to reply
            if webhook:
                reply_text = f"你好 {sender}! 我收到了你的消息: \"{content}\"\n\n这是 Hermes DingTalk Bot 测试回复。"
                payload = {
                    "msgtype": "markdown",
                    "markdown": {
                        "title": "Hermes Bot",
                        "text": reply_text,
                    }
                }
                try:
                    resp = self.http_client.post(webhook, json=payload, timeout=15.0)
                    logger.info("Reply sent! Status: %d, Body: %s", resp.status_code, resp.text[:200])
                except Exception as e:
                    logger.error("Failed to send reply: %s", e)
            else:
                logger.warning("No webhook URL, cannot reply!")
                
        except Exception as e:
            logger.error("Error in process: %s", e)
            traceback.print_exc()
        
        return dingtalk_stream.AckMessage.STATUS_OK, "OK"


def main():
    logger.info("Starting DingTalk test bot...")
    logger.info("Client ID: %s", CLIENT_ID)
    
    cred = dingtalk_stream.Credential(CLIENT_ID, CLIENT_SECRET)
    client = dingtalk_stream.DingTalkStreamClient(cred)
    
    handler = TestBotHandler()
    client.register_callback_handler(
        dingtalk_stream.ChatbotMessage.TOPIC, handler
    )
    
    logger.info("Connecting to DingTalk Stream Mode...")
    logger.info("Please send a message to the bot in DingTalk!")
    logger.info("Press Ctrl+C to stop")
    
    client.start_forever()


if __name__ == '__main__':
    main()
