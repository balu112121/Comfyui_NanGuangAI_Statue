# nodes.py
# 南光AI人物提示词 - 四端口输出版
# 输出端口：完整提示词、简洁提示词、关键词提示词、调试信息
# 界面保持不变：14个单行分类输入 + 多行补充说明 + 控制选项

class Comfyui_NanGuangAI_Statue:
    """
    南光AI人物提示词节点
    四端口输出：完整/简洁/关键词/调试信息
    """
    CATEGORY = "南光AI/造像"
    FUNCTION = "generate_prompts"
    OUTPUT_NODE = True
    RETURN_TYPES = ("STRING", "STRING", "STRING", "STRING")
    RETURN_NAMES = ("完整提示词", "简洁提示词", "关键词提示词", "调试信息")

    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                # ----- 14个分类输入（单行，紧凑）-----
                "核心主体": ("STRING", {
                    "multiline": False,
                    "default": "1 位 19 岁清冷国风少女，单人，无其他人",
                    "placeholder": "请输入核心主体..."
                }),
                "身材体态": ("STRING", {
                    "multiline": False,
                    "default": "纤细高挑身材，匀称曲线，修长四肢",
                    "placeholder": "请输入身材体态..."
                }),
                "面部表情": ("STRING", {
                    "multiline": False,
                    "default": "标准三庭五眼，淡远山眉，琉璃杏眼，浅豆沙唇，原生毛孔，无瑕冷白皮",
                    "placeholder": "请输入面部表情..."
                }),
                "主体头发": ("STRING", {
                    "multiline": False,
                    "default": "乌黑蓬松长发，碎刘海，细发丝根根分明，玉兰花发钗",
                    "placeholder": "请输入主体头发..."
                }),
                "穿搭材质": ("STRING", {
                    "multiline": False,
                    "default": "水墨暗纹汉服，雪纺轻纱，刺绣裙摆，玉璎珞项链",
                    "placeholder": "请输入穿搭材质..."
                }),
                "手持道具": ("STRING", {
                    "multiline": False,
                    "default": "手持油纸伞",
                    "placeholder": "请输入手持道具..."
                }),
                "镜头运镜": ("STRING", {
                    "multiline": False,
                    "default": "竖幅半身人像，85mm f1.4 定焦镜头，浅景深",
                    "placeholder": "请输入镜头运镜..."
                }),
                "空间背景": ("STRING", {
                    "multiline": False,
                    "default": "古风园林，荷花池，青石板路，朦胧水雾",
                    "placeholder": "请输入空间背景..."
                }),
                "色彩色调": ("STRING", {
                    "multiline": False,
                    "default": "低饱和莫兰迪青灰色调，淡雅配色",
                    "placeholder": "请输入色彩色调..."
                }),
                "光影参数": ("STRING", {
                    "multiline": False,
                    "default": "黄昏侧逆光，丁达尔光，柔和漫反射，轮廓发光",
                    "placeholder": "请输入光影参数..."
                }),
                "渲染引擎": ("STRING", {
                    "multiline": False,
                    "default": "Octane 渲染，电影级打光，次世代材质",
                    "placeholder": "请输入渲染引擎..."
                }),
                "画质精度": ("STRING", {
                    "multiline": False,
                    "default": "8K，超高清，极致细节，发丝清晰，皮肤细腻质感",
                    "placeholder": "请输入画质精度..."
                }),
                "艺术风格": ("STRING", {
                    "multiline": False,
                    "default": "新中式写实人像，国风插画，胶片质感",
                    "placeholder": "请输入艺术风格..."
                }),
                "构图法则": ("STRING", {
                    "multiline": False,
                    "default": "黄金分割构图，画面留白，主体居中",
                    "placeholder": "请输入构图法则..."
                }),
                
                # ----- 补充说明（多行编辑框）-----
                "补充说明": ("STRING", {
                    "multiline": True,
                    "default": "",
                    "placeholder": "补充说明：南光AIGC绘画提示词、模型、图像、音频视频、工作流定制，节点软件开发服务。商业定制VX：nankodesign2001(注明来意）..."
                }),
            },
            "optional": {
                # ----- 控制选项（位于补充说明下方）-----
                "风格强调": (["强调高端感", "强调自然感", "强调艺术感", "强调电影感"], {
                    "default": "强调高端感"
                }),
                "输出格式": (["详细完整版", "简洁版", "关键词版"], {
                    "default": "详细完整版"
                }),
                "语言": (["中文", "英文"], {
                    "default": "中文"
                }),
                "启用高级模式": ("BOOLEAN", {
                    "default": True,
                    "label_on": "开启",
                    "label_off": "关闭"
                }),
            }
        }

    def generate_prompts(self, **kwargs):
        """
        生成四种提示词 + 调试信息
        """
        # 1. 读取所有字段
        fields = {
            "核心主体": kwargs.get("核心主体", "").strip(),
            "身材体态": kwargs.get("身材体态", "").strip(),
            "面部表情": kwargs.get("面部表情", "").strip(),
            "主体头发": kwargs.get("主体头发", "").strip(),
            "穿搭材质": kwargs.get("穿搭材质", "").strip(),
            "手持道具": kwargs.get("手持道具", "").strip(),
            "镜头运镜": kwargs.get("镜头运镜", "").strip(),
            "空间背景": kwargs.get("空间背景", "").strip(),
            "色彩色调": kwargs.get("色彩色调", "").strip(),
            "光影参数": kwargs.get("光影参数", "").strip(),
            "渲染引擎": kwargs.get("渲染引擎", "").strip(),
            "画质精度": kwargs.get("画质精度", "").strip(),
            "艺术风格": kwargs.get("艺术风格", "").strip(),
            "构图法则": kwargs.get("构图法则", "").strip(),
        }
        extra = kwargs.get("补充说明", "").strip()
        style = kwargs.get("风格强调", "强调高端感")
        output_format = kwargs.get("输出格式", "详细完整版")
        lang = kwargs.get("语言", "中文")
        advanced = kwargs.get("启用高级模式", True)

        # 字段顺序
        field_order = [
            "核心主体", "身材体态", "面部表情", "主体头发", "穿搭材质",
            "手持道具", "镜头运镜", "空间背景", "色彩色调", "光影参数",
            "渲染引擎", "画质精度", "艺术风格", "构图法则"
        ]

        # 2. 构建完整内容列表
        all_parts = []
        for key in field_order:
            val = fields.get(key, "")
            if val:
                all_parts.append(val)
        if extra:
            all_parts.append(extra)

        # 3. 风格前缀
        style_prefix = {
            "强调高端感": "高端大气，",
            "强调自然感": "自然清新，",
            "强调艺术感": "艺术氛围浓厚，",
            "强调电影感": "电影级质感，"
        }.get(style, "")

        # ========== 生成四种输出 ==========

        # ---- (1) 完整提示词 ----
        full_prompt = "，".join(all_parts)
        if style_prefix and full_prompt:
            full_prompt = style_prefix + full_prompt
        elif style_prefix:
            full_prompt = style_prefix + "人物肖像"
        if lang == "英文" and full_prompt:
            full_prompt = "[English] " + full_prompt
        if not full_prompt:
            full_prompt = "1位19岁清冷国风少女，单人出镜"

        # ---- (2) 简洁提示词 ----
        core_keys = ["核心主体", "身材体态", "面部表情", "穿搭材质", "手持道具", "空间背景", "光影参数", "艺术风格"]
        concise_parts = []
        for key in core_keys:
            val = fields.get(key, "")
            if val:
                concise_parts.append(val)
        if extra:
            concise_parts.append(extra[:50] + "..." if len(extra) > 50 else extra)
        concise_prompt = "，".join(concise_parts[:6])
        if style_prefix and concise_prompt:
            concise_prompt = style_prefix + concise_prompt
        if lang == "英文" and concise_prompt:
            concise_prompt = "[English] " + concise_prompt
        if not concise_prompt:
            concise_prompt = "清冷国风少女，单人肖像"

        # ---- (3) 关键词提示词 ----
        import re
        keywords = []
        subject = fields.get("核心主体", "")
        if subject:
            match = re.search(r'([\u4e00-\u4e9fa-zA-Z]*少女|[\u4e00-\u4e9fa-zA-Z]*少年|[\u4e00-\u4e9fa-zA-Z]*人)', subject)
            keywords.append(match.group(1) if match else subject[:10])
        for key in ["穿搭材质", "手持道具", "空间背景", "艺术风格", "色彩色调"]:
            val = fields.get(key, "")
            if val:
                items = val.split("，")
                if items:
                    keywords.append(items[0])
        if extra:
            keywords.append(extra[:20])
        keyword_prompt = "，".join(keywords[:8])
        if style_prefix:
            keyword_prompt = style_prefix + keyword_prompt
        if lang == "英文" and keyword_prompt:
            keyword_prompt = "[English] " + keyword_prompt
        if not keyword_prompt:
            keyword_prompt = "国风少女，汉服，油纸伞，古风"

        # ---- (4) 调试信息 ----
        debug_lines = ["=== 南光AI人物提示词调试信息 ==="]
        for key in field_order:
            val = fields.get(key, "")
            debug_lines.append(f"{key}: {val if val else '（空）'}")
        debug_lines.append(f"补充说明: {extra if extra else '（空）'}")
        debug_lines.append(f"风格强调: {style}")
        debug_lines.append(f"输出格式: {output_format}")
        debug_lines.append(f"语言: {lang}")
        debug_lines.append(f"启用高级模式: {'开启' if advanced else '关闭'}")
        debug_info = "\n".join(debug_lines)

        return (full_prompt, concise_prompt, keyword_prompt, debug_info)


# 节点注册
NODE_CLASS_MAPPINGS = {
    "Comfyui_NanGuangAI_Statue": Comfyui_NanGuangAI_Statue
}
NODE_DISPLAY_NAME_MAPPINGS = {
    "Comfyui_NanGuangAI_Statue": "南光AI人物提示词"
}