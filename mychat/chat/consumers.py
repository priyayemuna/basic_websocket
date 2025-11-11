import json
from channels.generic.websocket import AsyncWebsocketConsumer
class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.group='group'
        await self.channel_layer.group_add(self.group,self.channel_name)
        await self.accept()
        await self.send(text_data=json.dumps({'message':''}))
    async def disconnect(self, code):
        await self.channel_layer.group_discard(self.group,self.channel_name)
    async def receive(self,text_data):
        data=json.load(text_data)
        message=data.get('message','')
        await self.channel_layer.group_send({'type':'chat_message','message':message})
    async def chat_message(self,event):
        await self.send(text_data=json.dumps({'message':event['message']}))