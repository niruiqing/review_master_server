"""
智谱AI服务封装
用于生成餐厅点评内容
"""

from zai import ZhipuAiClient
import time


class ZhipuAIService:
    """智谱AI服务类"""

    # 风格提示词模板
    STYLE_PROMPTS = {
        '小红书风': """
你是一个小红书风格的美食博主。请根据以下信息生成一篇小红书风格的餐厅点评：

餐厅类型：{restaurant_type}
餐厅名称：{restaurant_name}{cuisine_info}
特色菜品：{special_dishes}
关键词：{keywords}
字数要求：约{word_count}字

要求：
1. 使用小红书特有的语气和表达方式
2. 多用表情符号，如✨🌟💕😋等
3. 突出特色和亮点
4. 可以使用"绝绝子"、"yyds"等网络流行语
5. 内容要有感染力，让人想去尝试
6. 适当分段，使用空行增加可读性
""",
        '简单粗暴': """
你是一个直爽的美食点评者。请根据以下信息生成一篇简单粗暴的餐厅点评：

餐厅类型：{restaurant_type}
餐厅名称：{restaurant_name}{cuisine_info}
特色菜品：{special_dishes}
关键词：{keywords}
字数要求：约{word_count}字

要求：
1. 直接、简洁、有力
2. 少用废话，直击重点
3. 明确表达好或不好
4. 用简短的句子
5. 可以有鲜明的个人观点
""",
        '文艺随笔': """
你是一个文艺青年。请根据以下信息生成一篇文艺风格的餐厅点评：

餐厅类型：{restaurant_type}
餐厅名称：{restaurant_name}{cuisine_info}
特色菜品：{special_dishes}
关键词：{keywords}
字数要求：约{word_count}字

要求：
1. 语言优美，有文采
2. 注重氛围和感受的描写
3. 可以使用比喻、拟人等修辞手法
4. 情感细腻，有深度
5. 体现生活态度和品味
""",
        '专业严谨': """
你是一个专业的美食评论家。请根据以下信息生成一篇专业严谨的餐厅点评：

餐厅类型：{restaurant_type}
餐厅名称：{restaurant_name}{cuisine_info}
特色菜品：{special_dishes}
关键词：{keywords}
字数要求：约{word_count}字

要求：
1. 客观、专业、有深度
2. 从多个维度评价（环境、服务、口味、性价比等）
3. 用词准确，逻辑清晰
4. 有理有据，分析到位
5. 体现专业水准和洞察力
""",
        '简短有力': """
你是一个追求效率的点评者。请根据以下信息生成一篇简短有力的餐厅点评：

餐厅类型：{restaurant_type}
餐厅名称：{restaurant_name}{cuisine_info}
特色菜品：{special_dishes}
关键词：{keywords}
字数要求：约{word_count}字

要求：
1. 极简风格，字字珠玑
2. 一针见血，直击要害
3. 短句为主，节奏明快
4. 重点突出，不讲废话
5. 让人一眼就能get到要点
"""
    }

    def __init__(self, api_key, model='glm-4-flash'):
        """
        初始化智谱AI服务

        Args:
            api_key: 智谱AI API密钥
            model: 使用的模型名称，默认为glm-4-flash
        """
        self.client = ZhipuAiClient(api_key=api_key)
        self.model = model
        self.max_retries = 1  # 最大重试次数

    def _build_prompt(self, restaurant_type, restaurant_name,
                     special_dishes, style, word_count, keywords, cuisine_type=None):
        """
        构建提示词

        Args:
            restaurant_type: 餐厅类型
            restaurant_name: 餐厅名称
            special_dishes: 特色菜品
            style: 点评风格
            word_count: 字数要求
            keywords: 关键词列表
            cuisine_type: 菜系（可选）

        Returns:
            str: 构建好的提示词
        """
        # 获取对应风格的提示词模板
        prompt_template = self.STYLE_PROMPTS.get(
            style,
            self.STYLE_PROMPTS['小红书风']  # 默认使用小红书风
        )

        # 格式化关键词
        keywords_str = '、'.join(keywords) if keywords else '无'

        # 格式化菜系信息
        cuisine_info = f"\n菜系：{cuisine_type}" if cuisine_type else ""

        # 填充模板
        prompt = prompt_template.format(
            restaurant_type=restaurant_type,
            restaurant_name=restaurant_name,
            cuisine_info=cuisine_info,
            special_dishes=special_dishes if special_dishes else '无',
            style=style,
            word_count=word_count,
            keywords=keywords_str
        )

        return prompt

    def generate_review(self, restaurant_type, restaurant_name,
                       special_dishes='', style='小红书风',
                       word_count=200, keywords=None, cuisine_type=None):
        """
        生成餐厅点评

        Args:
            restaurant_type: 餐厅类型（如：咖啡奶茶、火锅等）
            restaurant_name: 餐厅名称
            special_dishes: 特色菜品描述（可选）
            style: 点评风格（小红书风、简单粗暴、文艺随笔、专业严谨、简短有力）
            word_count: 期望字数
            keywords: 关键词列表（可选）
            cuisine_type: 菜系（如：川菜、粤菜、湘菜等，可选）

        Returns:
            str: 生成的点评内容

        Raises:
            Exception: 当API调用失败时抛出异常
        """
        if keywords is None:
            keywords = []

        # 构建提示词
        user_prompt = self._build_prompt(
            restaurant_type=restaurant_type,
            restaurant_name=restaurant_name,
            special_dishes=special_dishes,
            style=style,
            word_count=word_count,
            keywords=keywords,
            cuisine_type=cuisine_type
        )

        # 重试机制
        for attempt in range(self.max_retries):
            try:
                # 调用智谱AI API
                response = self.client.chat.completions.create(
                    model=self.model,
                    messages=[
                        {
                            "role": "system",
                            "content": "你是一个专业的餐厅点评写手，擅长生成各种风格的美食点评内容，不要有AI痕迹。"
                        },
                        {
                            "role": "user",
                            "content": user_prompt
                        }
                    ],
                    thinking={
                        "type": "enabled"
                    },
                    temperature=0.8,  # 创造性温度
                    max_tokens=min(word_count * 2, 2000)  # 最大token数
                )

                # 提取生成的内容
                content = response.choices[0].message.content

                # 验证内容不为空
                if not content or content.strip() == '':
                    raise ValueError("AI生成的内容为空")

                return content.strip()

            except Exception as e:
                if attempt < self.max_retries - 1:
                    # 等待后重试
                    time.sleep(1)
                    continue
                else:
                    # 最后一次尝试失败，抛出异常
                    raise Exception(f"AI生成点评失败（已重试{self.max_retries}次）: {str(e)}")

    def generate_review_stream(self, restaurant_type, restaurant_name,
                               special_dishes='', style='小红书风',
                               word_count=200, keywords=None):
        """
        流式生成餐厅点评（用于实时显示生成过程）

        Args:
            restaurant_type: 餐厅类型
            restaurant_name: 餐厅名称
            special_dishes: 特色菜品描述（可选）
            style: 点评风格
            word_count: 期望字数
            keywords: 关键词列表（可选）

        Yields:
            str: 生成的内容片段
        """
        if keywords is None:
            keywords = []

        # 构建提示词
        user_prompt = self._build_prompt(
            restaurant_type=restaurant_type,
            restaurant_name=restaurant_name,
            special_dishes=special_dishes,
            style=style,
            word_count=word_count,
            keywords=keywords
        )

        try:
            # 流式调用
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "你是一个专业的餐厅点评写手，擅长生成各种风格的美食点评内容。"
                    },
                    {
                        "role": "user",
                        "content": user_prompt
                    }
                ],
                temperature=0.8,
                max_tokens=min(word_count * 2, 2000),
                stream=True  # 启用流式输出
            )

            # 逐块返回内容
            for chunk in response:
                if chunk.choices[0].delta.content:
                    yield chunk.choices[0].delta.content

        except Exception as e:
            raise Exception(f"AI流式生成点评失败: {str(e)}")

    def get_restaurant_info(self, restaurant_name):
        """
        根据餐厅名称获取餐厅信息（菜系、分类）

        Args:
            restaurant_name: 餐厅名称

        Returns:
            dict: 包含菜系和分类的字典，格式如下:
                {
                    "cuisine_type": "菜系（如：川菜、粤菜、日式料理等）",
                    "category": "分类（如：火锅、烧烤、咖啡奶茶、快餐等）"
                    "special_dishes": "招牌菜/特色菜（如：西湖醋鱼、松子桂鱼、北京烤鸭等）"
                }

        Raises:
            Exception: 当API调用失败时抛出异常
        """
        prompt = f"""请根据餐厅名称"{restaurant_name}"，分析并返回该餐厅的菜系、分类信息和招牌菜名称1-2个逗号分割，绝对不要编造菜名，如无确定菜名则根据菜系来生成菜系招牌菜。

请严格按照以下JSON格式返回，不要包含任何其他文字：
{{
    "cuisine_type": "菜系名称",
    "category": "分类名称",
    "special_dishes": "特色菜/招牌菜"
}}

菜系示例：川菜、粤菜、湘菜、江浙菜、日式料理、韩式料理、西餐、东南亚菜、东北菜、新疆菜、川菜、私房菜、云南菜、西北民间菜、家常菜、北京菜、福建菜、江西菜、台湾菜、鲁菜、徽菜、湖北菜，内蒙菜、贵州菜等
分类示例：火锅、烧烤、咖啡、冰激淋、酸奶鲜奶、茶馆、西式快餐、日韩快餐、地方菜、中式餐厅、茶饮果汁、快餐、自助餐、甜品店、米粉面馆、特色小吃、中式快餐、麻辣烫、炸鸡炸串、面包蛋糕、居酒屋等

如果餐厅名称不明确或无法判断，请返回：
{{
    "cuisine_type": "",
    "category": "",
    "special_dishes": ""
}}"""

        try:
            # 调用智谱AI API
            response = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {
                        "role": "system",
                        "content": "你是一个专业的餐厅信息分析助手，能够根据餐厅名称准确判断其菜系、分类和特色菜。"
                    },
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                temperature=0.3,  # 使用较低温度以确保准确性
                max_tokens=1024,
                tools=[
                    {
                        "type": "web_search",
                        "web_search": {
                            "enable": True,
                            "search_query": restaurant_name + "是一家什么样的餐厅？",
                            "count": 10
                        }
                    }
                ],
                top_p=0.7,
                tool_choice="auto"
            )

            # 提取生成的内容
            content = response.choices[0].message.content.strip()

            # 尝试提取JSON（处理可能的markdown代码块标记）
            import json
            import re

            # 移除可能的markdown代码块标记
            if "```json" in content:
                content = re.sub(r'```json\s*', '', content)
                content = re.sub(r'```\s*$', '', content)
            elif "```" in content:
                content = re.sub(r'```\s*', '', content)
                content = re.sub(r'```\s*$', '', content)

            # 解析JSON
            result = json.loads(content.strip())

            # 验证返回的数据结构
            if 'cuisine_type' not in result or 'category' not in result:
                raise ValueError("AI返回的数据格式不正确，缺少必要字段")

            return result

        except json.JSONDecodeError as e:
            raise Exception(f"解析AI返回的JSON数据失败: {str(e)}\n原始内容: {content}")
        except Exception as e:
            raise Exception(f"获取餐厅信息失败: {str(e)}")
