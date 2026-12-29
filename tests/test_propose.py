from .bot import SENDER


async def test_propose_pings_others(bot, plugin, db):
    await bot.send("!startmeeting")
    await bot.send("hello.", sender="@alice:example.com")
    await bot.send("!propose use python")
    meeting_logs = await db.fetch("SELECT * FROM meeting_logs")
    assert meeting_logs[2]["tag"] == "propose"
    reply = bot.sent[-1].content.body
    assert reply == "PROPOSED: use python (@alice:example.com)"
    assert SENDER not in reply
