import json, urllib.request

VOICE="https://robin12300-snailai.github.io/australia-ai-daily/voices/aunews_20261130_1030.mp3"
HTML="https://robin12300-snailai.github.io/australia-ai-daily/2026-11-30.html"

content = f"""## 📰 澳洲AI日报 | 2026-11-30（周一）

**【悉尼头条】**
> ① **SCX.ai（悉尼ASX:SCX）今晨签香港Z.ai**：把中国最新大模型以「免费」接进澳洲主权AI云，赌企业采用上升，但受监管行业仍因治理/隐私/国安观望（AFR头版）
> ② **TCS亚太峰会「The Accelerators」今日悉尼**：企业领袖现场vibe-coding工作坊，零编码经验上手
> ③ **澳科学院喊话**：对AI公司/数据中心营收征**2.5% levy**建主权算力，否则「数据中心建在澳洲、成果IP流失海外」
> ④ **ABC：年轻人转投「抗AI」职业**——会计/行政/程序员/广告营销高风险，技工/医疗受捧

**【全国/落地】**
> ⑤ Albanese确认年底AI立法草案**跳票**、改走漫长盛夏咨询、一法多法未定（JSCAI 46项建议）
> ⑥ **KPMG冷水**：75%澳企把AI列投资优先，**仅2%达成熟ROI**（全球10%）——卖「转型」不卖「工具」
> ⑦ 澳新签CSP 2.0扩AI治理/测试/多语言模型合作；北领地牧场主+原住民结盟反天然气AI数据中心

**🎯 市场机会 TOP3（企业AI应用主线）**
1. **「10天倒计时+TGA 12/7咨询」双钩子锁3家诊所/会计所**：OAIC四问+知情同意+人工复核+数据留澳，做一页纸「AI合规体检」（Andrew诊所类场景可直接复制）
2. **卖「AI转型」接住2% vs 75%的ROI落差**：选1个高频流程、定处理时间/错误率基线再上自动化；12/4 Xero Builder Day（FREE）抓会计所转介绍
3. **「多模型路由+数据分级」Sale**：接住SCX×Z.ai与主权算力风向——哪些流程可用便宜模型降本、哪些数据绝不能出境

**🎓 教育机会**：12/10披露+AI scribe合规英文短课 / Vibe-coding for SMB工作坊 / AI-proof职业家长讲座

> ⏰ **硬期限**：12/7 TGA咨询、12/10 隐私法自动决策披露（仅剩10天）、12/4 Xero Builder Day、12/6–12 NeurIPS悉尼

🎧 **语音收听**：[点击收听]({VOICE})

📄 **完整版报告**：[点击查看]({HTML})"""

payload = {"msgtype": "markdown", "markdown": {"content": content}}
hooks = {
    "总管家大群": "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=eff50857-abc2-4122-b6ad-e66572ccda9d",
    "澳洲AI速报群": "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=5c17de15-e8b8-4e59-9f53-37a2ec1c6e6c",
}
# 自检：三件套
assert "点击收听" in content and VOICE in content, "语音链接缺失"
assert "点击查看" in content and HTML in content, "HTML链接缺失"
assert "市场机会 TOP3" in content, "文字简报缺失"
print("SELF-CHECK PASS: 文字+语音+HTML 三件套齐备")
print("MSG LEN:", len(content))

for name, url in hooks.items():
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            res = json.loads(r.read().decode("utf-8"))
        print(f"{name}: errcode={res.get('errcode')} errmsg={res.get('errmsg')}")
    except Exception as e:
        print(f"{name}: ERROR {e}")
