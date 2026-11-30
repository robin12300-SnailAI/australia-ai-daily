import json, urllib.request

VOICE="https://robin12300-snailai.github.io/australia-ai-daily/voices/aunews_20261201_1030.mp3"
HTML="https://robin12300-snailai.github.io/australia-ai-daily/2026-12-01.html"

content = f"""## 📰 澳洲AI日报 | 2026-12-01（周二）

**【悉尼头条·深读】**
> ① **UTS领衔联邦CRC-P造AI航天器**：A$290万拨款/总投A$600万，生成式AI直接把需求变成可制造结构，从几个月压到几天（UTS＋Bradfield先进制造中心＋悉尼Fordyno）
> ② **HotDoc今起把AI文档助手免费给合资格GP诊所**：自动读转诊/化验/专科信、匹配病人、建议归档，人工确认才导入Best Practice，已处理30万+文档——与Andrew诊所类场景直接同构（重点：数据存哪/模型是谁/出错怎么追溯，公告没说）
> ③ **悉尼Puralink融资A$640万**：管道检测机器人Ferret＋PuralinkOS数据平台
> ④ **悉尼Genesys峰会**：Australian Retirement Trust试水AI全量通话质检；SharonAI悉尼8,208张B300 GPU集群12月中交付、2027年1月计费

**【全国/监管】**
> ⑤ **ASIC警告"极其像人"AI语音机器人冷呼谈养老金**：套余额诱导换基金吃手续费，专员"最安全的做法就是挂断"
> ⑥ **ASD＋内政部**：前沿AI把攻击窗口从"天"压到"小时"、预告"漏洞风暴"，仅2%澳机构恢复方案扛得住；**DTA今起强制联邦门户给AI机器人贴披露标签**
> ⑦ **昆州冻结Anthropic首个澳洲数据中心**所在的A$320亿Western Downs园区60工作日（730份意见，决策推到2027）；KPMG：75%澳企列AI优先、**仅2%达成熟ROI**

**🎯 市场机会 TOP3（企业AI应用主线）**
1. **拿HotDoc免费助手当"诊所AI落地样板"锁3家诊所/会计所**：一页纸"AI文档助手＋合规体检"——接既有系统/只读起步/人最终拍板/数据留澳；话术"立法推迟，但12-7 TGA与12-10披露不会等"
2. **卖"AI转型"接住2% vs 75% ROI落差**：选1个高频流程、定处理时间/错误率基线再上自动化；12/4 Xero Builder Day（FREE，Level 26/45 Clarence St）抓会计所转介绍
3. **"AI交互披露＋人工兜底"合规包**：接住ASIC＋DTA＋OAIC三重信号——聊天窗口加"自动助手"标签/人工升级路径/低置信转人工/留痕，12-10大限前可收费的短平快交付

**🎓 教育机会**：12-10披露＋AI scribe合规英文短课 / Vibe-coding for SMB工作坊 / AI安全与合规披露企业内训

> ⏰ **硬期限**：12/7 TGA scribe咨询（剩6天）、12/10 隐私法自动决策披露（剩9天，健康机构无论规模在内）、12/2 AI工程峰会悉尼、12/4 Xero Builder Day、12/6–12 NeurIPS悉尼主会场

🎧 **语音收听**：[点击收听]({VOICE})

📄 **完整版报告**：[点击查看]({HTML})"""

payload = {"msgtype": "markdown", "markdown": {"content": content}}
hooks = {
    "总管家大群": "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=eff50857-abc2-4122-b6ad-e66572ccda9d",
    "澳洲AI速报群": "https://qyapi.weixin.qq.com/cgi-bin/webhook/send?key=5c17de15-e8b8-4e59-9f53-37a2ec1c6e6c",
}
# 自检：三件套（文字+语音+HTML）
assert "市场机会 TOP3" in content, "文字简报缺失"
assert "点击收听" in content and VOICE in content, "语音链接缺失"
assert "点击查看" in content and HTML in content, "HTML链接缺失"
assert "100.84" not in content and "http://" not in content.replace("https://",""), "存在非公网https链接"
print("SELF-CHECK PASS: 文字+语音+HTML 三件套齐备，链接均公网https")
print("MSG LEN:", len(content))

results = {}
for name, url in hooks.items():
    errcode = None
    for attempt in (1, 2):
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=25) as r:
                res = json.loads(r.read().decode("utf-8"))
            errcode = res.get("errcode")
            print(f"{name} [try {attempt}]: errcode={errcode} errmsg={res.get('errmsg')}")
            if errcode == 0:
                break
        except Exception as e:
            print(f"{name} [try {attempt}]: ERROR {e}")
    results[name] = errcode

print("=== SUMMARY ===")
for name, code in results.items():
    print(f"{name}: {'OK' if code==0 else 'FAIL'} (errcode={code})")
print("ALL GROUPS OK" if all(v==0 for v in results.values()) else "HAS FAILURE")
