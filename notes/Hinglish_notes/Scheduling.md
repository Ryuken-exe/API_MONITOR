Python Schedule Library – Functions Notes
Python ki schedule library ke important functions aur unke uses:

1. schedule.every()
Kisi task ka scheduling interval set karne ke liye use hota hai.

Example: schedule.every(5)

2. schedule.seconds
Task ko seconds ke interval par execute karne ke liye use hota hai.

Example: schedule.every(5).seconds

3. schedule.minutes
Task ko minutes ke interval par execute karta hai.

Example: schedule.every(2).minutes

4. schedule.hours
Task ko hours ke interval par execute karta hai.

Example: schedule.every(1).hours

5. schedule.day
Task ko daily schedule karne ke liye use hota hai.

Example: schedule.every().day

6. schedule.week
Task ko weekly schedule karne ke liye use hota hai.

Example: schedule.every().week

7. schedule.monday()
Task ko har Monday execute karne ke liye use hota hai.

Example: schedule.every().monday

8. schedule.at()
Kisi specific time par task execute karne ke liye use hota hai.

Example: schedule.every().day.at("09:00")

9. schedule.do()
Scheduled task ke andar function execute karne ke liye use hota hai.

Example: schedule.every(5).seconds.do(task)

10. schedule.run_pending()
- Jo scheduled tasks execute hone ke liye ready hain, unhe run karta hai.

11. schedule.cancel_job()
- Kisi particular scheduled job ko cancel karne ke liye use hota hai.

12. schedule.clear()
- Saare scheduled jobs ko remove karne ke liye use hota hai.

13. schedule.get_jobs()
- Saare scheduled jobs ki list return karta hai.

14. schedule.idle_seconds()
- Next scheduled job execute hone tak kitne seconds bache hain, ye batata hai.

15. schedule.next_run()
- Next scheduled job ka execution time batata hai.

16. schedule.run_all()
- Saare scheduled jobs ko immediately execute karta hai, chahe unka scheduled time hua ho ya nahi.

17. schedule.repeat()
- Function ko repeat karne ke liye decorator ke roop mein use hota hai.

18. schedule.tag()
- Scheduled jobs ko ek particular tag assign karne ke liye use hota hai.

19. schedule.clear(tag)
- Particular tag wale scheduled jobs ko remove karta hai.