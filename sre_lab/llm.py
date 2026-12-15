import os
DEFAULT_MODEL='openrouter:x-ai/grok-4.6'
DEFAULT_MAX_TOKENS=4096
def model_name():return os.environ.get('SRE_LAB_MODEL',DEFAULT_MODEL)
def _max_tokens():
    raw=os.environ.get('SRE_LAB_MAX_TOKENS')
    if not raw:return DEFAULT_MAX_TOKENS
    try:return max(1,int(raw))
    except ValueError:return DEFAULT_MAX_TOKENS
def get_model():
    name=model_name()
    if name=='offline':
        from .offline_model import OfflineSREModel
        return OfflineSREModel()
    if not os.environ.get('OPENROUTER_API_KEY'):
        raise RuntimeError('OPENROUTER_API_KEY is required for OpenRouter. Set it in your terminal; never commit it.')
    from langchain.chat_models import init_chat_model
    return init_chat_model(name,temperature=0,max_tokens=_max_tokens())
