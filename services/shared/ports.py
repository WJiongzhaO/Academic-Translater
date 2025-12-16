# services/shared/ports.py
"""
微服务端口配置
统一管理所有微服务的端口配置，确保端口不冲突
"""

class ServicePorts:
    """微服务端口配置类"""
    
    # 服务端口分配
    COORDINATOR_PORT = 8000      # 协调器服务
    TEXT_TRANSLATION_PORT = 8001 # 文本翻译服务
    IMAGE_TRANSLATION_PORT = 8002 # 图片翻译服务
    TERM_SERVICE_PORT = 8003     # 术语服务
    PDF_TRANSLATION_PORT = 8004  # PDF翻译服务
    
    # 服务URL配置（用于服务间调用）
    @classmethod
    def get_service_url(cls, service_name: str, host: str = "localhost") -> str:
        """
        获取服务URL
        
        参数:
            service_name: 服务名称 (coordinator, text_translation, image_translation, term_service, pdf_translation)
            host: 主机地址，默认为localhost
            
        返回:
            服务完整URL
        """
        port_map = {
            "coordinator": cls.COORDINATOR_PORT,
            "text_translation": cls.TEXT_TRANSLATION_PORT,
            "image_translation": cls.IMAGE_TRANSLATION_PORT,
            "term_service": cls.TERM_SERVICE_PORT,
            "pdf_translation": cls.PDF_TRANSLATION_PORT,
        }
        
        if service_name not in port_map:
            raise ValueError(f"未知的服务名称: {service_name}")
            
        return f"http://{host}:{port_map[service_name]}"
    
    # 常用服务URL快捷方法
    @classmethod
    def coordinator_url(cls, host: str = "localhost") -> str:
        return cls.get_service_url("coordinator", host)
    
    @classmethod
    def text_translation_url(cls, host: str = "localhost") -> str:
        return cls.get_service_url("text_translation", host)
    
    @classmethod
    def image_translation_url(cls, host: str = "localhost") -> str:
        return cls.get_service_url("image_translation", host)
    
    @classmethod
    def term_service_url(cls, host: str = "localhost") -> str:
        return cls.get_service_url("term_service", host)
    
    @classmethod
    def pdf_translation_url(cls, host: str = "localhost") -> str:
        return cls.get_service_url("pdf_translation", host)