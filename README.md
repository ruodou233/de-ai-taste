# 去 AI 味｜Writing Humanizer

为了弄明白文章里的 AI 味到底是怎么来的，我从 B 站、V2EX、少数派等社区收集了几百条真实材料，研究大家在吐槽什么，做了这个去 AI 味的 skill。

2026 年 6 月那次，9 个社区的材料去重后还剩 567 条。里面有读者的吐槽，也有写作者自己的拆解。

后来补采时，看到两条意见特别有意思。有人受不了 AI 动不动就说“这不代表……”，另一个人却说，学数学时，他最想知道公式在哪儿不能用。[我怎么把这两条意见写进同一条规则](references/community-2026-12.md)。

用它改文章，**先批注，改哪句你说了算。** 那些有点怪、但一看就知道是你写的句子，尽管留着。

It flags formulaic phrasing and suggests edits in the original language. You choose which changes to apply.

## 用两句话试试

[安装](#安装)后，把下面这段发给 Agent（智能助手）：

> 用 de-ai-taste 帮我看看这条给邻居的停水通知。只批注，别改稿。
>
> 好的，我来为您总结。周三下午三点停水两小时，请提前储水。

**预期批注（虚构示例）**　“好的，我来为您总结。”像助手在回复提问，邻居只需要知道停水安排。建议删掉这句。

这一步原稿不动。你确认只删第一句后，剩下的应当一字不变：“周三下午三点停水两小时，请提前储水。”

也可以用一种语言提问，审另一种语言的稿子。比如：

> 用中文批注这条英文通知，保留英文原稿。
>
> Sure, here’s the announcement you requested. The library closes at 5 p.m. on Friday.

第一句是助手在回话，建议整句删掉。你同意后，通知就只剩 “The library closes at 5 p.m. on Friday.”

## 哪些文字可以拿来过一遍

- **AI 帮忙写过的初稿**：“帮我去 AI 味，保留我的观点和语气。”找出助手腔、套话和不必要的总结。
- **产品介绍和 README**：“这段介绍太像宣传稿了，帮我看看哪里该改。”把空泛的赞美换成读者能理解的具体用途，把有个性的说法留下来。
- **工作文档与长文章**：“检查一下这篇文章的 AI 感，先给我修改建议。”通读全文，看看是不是每段都一个节奏、每节都强行收尾，再逐条讨论怎么改。
- **故事、随笔和个人表达**：“帮我看看哪些描写像套模板，别把我的语气改没了。”关注空转的比喻、假具体和人物标签。

只想校对错别字，直接让助手校对就好。这里看的是表达习惯，不能据此鉴定一篇文章是谁写的。

## 有时删一句就够了

比如一篇活动回顾里写了这么一段（自拟）：

> 周三读书会坐满了。这不代表人人爱读书，也不能说明别的活动不受欢迎。

如果上下文没人讨论大家的阅读习惯，也没人比较活动人气，建议把后面那句整个删掉。两次辩解，给一条批注就够了。

换成“这次只测了主模板的字符数，无法推算每轮费用”，我会留下。否则读者很容易把省下来的字数当成能省下来的钱。

[信号库](references/ai-taste-signals.md)按读稿时遇到的问题整理，从开场寒暄、反复辩解，到故事里人人说话像同一个人。每一处都先看删掉会损失什么。话说得太满就收紧，有用的意思被句子挡住了才改写。如果一种改法缺少亲身经历或数据，会标出缺口。你选了这个办法才需要补材料。

## 怎么选要改的地方

正式建议按改完值不值得分三档。第 1 档改后明显更好，第 2 档有得有失，第 3 档虽然少了些模板感，我更建议留原句。像只有一处用力过猛的破折号，没到正式建议门槛，会放进观察项，编号以 O 开头。正常停顿直接略过。

- 能直接删就标明删哪句。需要改写时，编辑会按情况直说、合并、调序或只改格式。你只要回编号。
- 回“按推荐”，只改第 1、2 档。回“全部改”，改三档正式建议。两种都不动观察项。
- 回“3 5 O2，重改”，只动这三处。也可以选“观察项全部”。
- 选“轻改”只删换词句，不重组句子。默认的“标准”可以重写问题句，“重改”可以跨句调整。幅度不够就跳过并告诉你，不擅自改到别处。

## 安装

先看 [审阅流程](SKILL.md)和[信号库](references/ai-taste-signals.md)。两份都是 Markdown 文档，审稿无需额外脚本或 API 密钥。已有 Node.js 和 npx 的话，在项目根目录运行下面的命令，按提示选择助手和安装范围。

```sh
npx skills add ruodou233/de-ai-taste
```

也可以直接用 Git 安装，按你用的助手选一条即可。

**Codex（当前项目）**　在项目根目录运行。

```bash
git clone https://github.com/ruodou233/de-ai-taste.git .agents/skills/de-ai-taste
```

**Claude Code（当前用户的所有项目）**

```bash
git clone https://github.com/ruodou233/de-ai-taste.git ~/.claude/skills/de-ai-taste
```

其他助手也可以直接读这两份文件。只贴 `SKILL.md` 会缺少逐条判断的依据。

## 更新

模型在变，写作癖好也会变。比如一个破折号到底能说明什么，可以看看 [lieflat 的实测](https://github.com/larashero3-dotcom/lieflat-less-ai-tone)。我会继续更新信号库。用 Git 安装的，进入安装目录执行 `git pull --ff-only` 即可更新。

<!-- skill-support -->
<a id="skill-help"></a>

## 需要帮忙，或想给我提个建议？

我是错误乱码。这个技能免费分享给你。

它有没有把一句特别像你的话，也当成套话挑了出来？我很想看看这种误判。举一句不涉及隐私的例子就行。

遇到困难或想提建议，可以[在 GitHub 公开留言](https://github.com/ruodou233/de-ai-taste/issues/new)，也欢迎直接提 PR。哪怕只留一句话也行。不用 GitHub 的话，在小红书找「错误乱码」、微信公众号找「能工智人错误乱码」，或在 B 站找「若逗道人」。

不知道怎么写，就跟助手说“帮我把刚才的问题整理成给作者的留言”。先看草稿，删掉隐私再发送。只在聊天里说，我还收不到。

**[查看版本](https://github.com/ruodou233/de-ai-taste/tags)** · [更新说明](https://github.com/ruodou233/de-ai-taste/releases)　想让助手用时自动检查，可以说“以后用这个技能时，允许检查 GitHub 上的新版”。支持运行 Python 3.9+ 的助手可用技能目录里的 `python3 -I scripts/skill_update.py --online` 读取本仓库的公开版本清单，结果按仓库在本机缓存 24 小时。GitHub 能看到请求来源，脚本不上传对话或本地文件，也不会安装更新。可以说“以后不用提示，也不要检查更新”。
<!-- /skill-support -->

## 相关 Skill 推荐

- [domain-explorer](https://github.com/ruodou233/domain-explorer)：速通新领域：入门、转行、选课题，先把来龙去脉和各路说法弄明白<br>Get up to speed on a new topic through its history, competing approaches, expert debates, and practical experience.
- [improve-product-plan](https://github.com/ruodou233/improve-product-plan)：想做成一个作品？把应用、工具、自动化和游戏想法打磨成能开工的方案<br>Plan product requirements and MVP scope, then produce a development spec with milestones and acceptance criteria.

完整目录见 [GitHub 主页](https://github.com/ruodou233)。

## License

MIT
