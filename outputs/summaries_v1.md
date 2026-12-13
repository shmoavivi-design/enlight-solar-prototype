# Operations summaries - top 10 events

### SITE2 - ירידות חוזרות של ממירים רבים יחד באתר 2
**מה קרה:** באתר 2 ממירים רבים ירדו בייצור באותו זמן, ובדרך כלל עוד 8 ממירים היו נמוכים יחד עם כל ממיר. זה קרה ב-24 ימים שונים בין 2020-05-15 ל-2020-06-15 (‏174 אירועים של ממירים, 21 ממירים בסך הכול), בדרך כלל בין 10:15 ל-14:00. לא היו קריאות חסרות. כשכל כך הרבה ממירים יורדים יחד, הסיבה כנראה ברמת האתר ולא בממיר בודד. הנתונים הם AC בלבד, ואי אפשר לדעת בוודאות איפה הבעיה.
**גודל האובדן:** 616,644 kWh (‏84.8% מתחת לצפוי: 110,470 במקום 727,115 kWh בזמני האירועים). חומרה: גבוהה.
**סיבות אפשריות:**
1. הגבלת ייצור יזומה (curtailment) מצד הרשת, או הגבלה בנקודת החיבור לרשת (interconnect limits) [O&M Best Practices (NREL 2018), p. 74, section 9 System Monitoring, Software Solutions, and Data].
2. ויסות של תפוקת האתר במסגרת התפעול (modulating output), שמקשה להסיק מסקנות מנתוני הניטור [O&M Best Practices (NREL 2018), p. 74, section 9 System Monitoring, Software Solutions, and Data].
**בדיקות מומלצות:**
1. לבדוק ברישומי התפעול אם בימים ובשעות האלה הייתה הגבלת ייצור (curtailment) או שינוי הגדרות [O&M Best Practices (NREL 2018), p. 50, section 6.5 PV Plant Operations].
2. לוודא שמערכת הניטור מסמנת curtailment ומגבלות חיבור, כדי שלא ייספרו כתקלה [O&M Best Practices (NREL 2018), p. 74, section 9 System Monitoring, Software Solutions, and Data].

---

### E001 - חולשה מתמשכת בממיר bvBOhCH3iADSZry (אתר 1)
**מה קרה:** בין 2020-05-23 08:00 ל-2020-06-17 15:00 הממיר bvBOhCH3iADSZry באתר 1 ייצר יום אחרי יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. אף ממיר אחר באתר לא היה נמוך באותו זמן, חוץ מ-1BY6WEcLGh8j5v7, שהיה לו אירוע חופף בזמן. הנתונים שלנו הם AC בלבד, ולכן אי אפשר לדעת אם הבעיה בממיר עצמו או בפאנלים שלפניו.
**גודל האובדן:** 12,769 kWh (‏7.9% מתחת לצפוי: 149,184 במקום 161,953 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. לכלוך (soiling) על הפאנלים מוריד את הייצור, במיוחד כשהוא לא אחיד, למשל לשלשת ציפורים [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
2. תקלות ברמת ה-string או ה-module במערך ה-DC, שמערכת הניטור לבדה לא תמיד מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
3. צל מצמחייה שגדלה ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית של המערך: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי למצוא פאנלים או strings חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה ויזואלית של לכלוך וצמחייה, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E002 - חולשה מתמשכת בממיר rrq4fwE8jgrTyWY (אתר 2)
**מה קרה:** בין 2020-05-23 07:30 ל-2020-05-30 16:45 הממיר rrq4fwE8jgrTyWY באתר 2 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. בדרך כלל עוד 3 ממירים באתר היו נמוכים באותו זמן, ולממירים רבים אחרים באתר היו אירועים חופפים בזמן. לכן ייתכן שחלק מהאובדן קשור לאתר כולו ולא רק לממיר הזה. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 8,861 kWh (‏19.2% מתחת לצפוי: 37,202 במקום 46,063 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E003 - חולשה מתמשכת בממיר Et9kgGMDl729KT4 (אתר 2)
**מה קרה:** בין 2020-06-02 08:00 ל-2020-06-10 14:30 הממיר Et9kgGMDl729KT4 באתר 2 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. בדרך כלל עוד 2 ממירים באתר היו נמוכים באותו זמן, ולממירים רבים אחרים באתר היו אירועים חופפים בזמן. לכן ייתכן שחלק מהאובדן קשור לאתר כולו. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 7,761 kWh (‏26.9% מתחת לצפוי: 21,060 במקום 28,821 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E004 - חולשה מתמשכת בממיר Et9kgGMDl729KT4 (אתר 2)
**מה קרה:** בין 2020-05-21 07:45 ל-2020-05-26 16:45 הממיר Et9kgGMDl729KT4 באתר 2 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. בדרך כלל עוד 2 ממירים באתר היו נמוכים באותו זמן, ולממירים אחרים באתר היו אירועים חופפים בזמן. לכן ייתכן שחלק מהאובדן קשור לאתר כולו. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 7,679 kWh (‏23.3% מתחת לצפוי: 25,335 במקום 33,013 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E005 - חולשה מתמשכת בממיר Quc1TzYxW2pYoWX (אתר 2)
**מה קרה:** בין 2020-06-02 08:00 ל-2020-06-10 14:30 הממיר Quc1TzYxW2pYoWX באתר 2 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. בדרך כלל עוד 3 ממירים באתר היו נמוכים באותו זמן, ולממירים אחרים באתר היו אירועים חופפים בזמן. לכן ייתכן שחלק מהאובדן קשור לאתר כולו. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 7,033 kWh (‏26.3% מתחת לצפוי: 19,728 במקום 26,760 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E006 - חולשה מתמשכת בממיר LYwnQax7tkwH5Cb (אתר 2)
**מה קרה:** בין 2020-05-23 07:30 ל-2020-05-28 16:30 הממיר LYwnQax7tkwH5Cb באתר 2 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. בדרך כלל עוד 2 ממירים באתר היו נמוכים באותו זמן, ולממירים אחרים באתר היו אירועים חופפים בזמן. לכן ייתכן שחלק מהאובדן קשור לאתר כולו. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 6,395 kWh (‏23.9% מתחת לצפוי: 20,327 במקום 26,722 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E007 - חולשה מתמשכת בממיר 1BY6WEcLGh8j5v7 (אתר 1)
**מה קרה:** בין 2020-06-02 08:15 ל-2020-06-17 15:00 הממיר 1BY6WEcLGh8j5v7 באתר 1 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. אף ממיר אחר באתר לא היה נמוך באותו זמן, חוץ מ-bvBOhCH3iADSZry, שהיה לו אירוע חופף בזמן. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 6,315 kWh (‏6.7% מתחת לצפוי: 88,101 במקום 94,416 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E008 - חולשה מתמשכת בממיר LYwnQax7tkwH5Cb (אתר 2)
**מה קרה:** בין 2020-06-02 08:00 ל-2020-06-10 14:30 הממיר LYwnQax7tkwH5Cb באתר 2 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. בדרך כלל עוד 2 ממירים באתר היו נמוכים באותו זמן, ולממירים אחרים באתר היו אירועים חופפים בזמן. לכן ייתכן שחלק מהאובדן קשור לאתר כולו. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 6,158 kWh (‏23.1% מתחת לצפוי: 20,547 במקום 26,705 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].

---

### E009 - חולשה מתמשכת בממיר 81aHJ1q11NBPMrL (אתר 2)
**מה קרה:** בין 2020-05-21 10:00 ל-2020-05-24 16:30 הממיר 81aHJ1q11NBPMrL באתר 2 ייצר כל יום פחות מ-95% מהממירים השכנים, ולא היו קריאות חסרות. בדרך כלל עוד 3 ממירים באתר היו נמוכים באותו זמן, ולממירים אחרים באתר היו אירועים חופפים בזמן. לכן ייתכן שחלק מהאובדן קשור לאתר כולו. הנתונים הם AC בלבד, ואי אפשר לדעת אם הבעיה בממיר או בפאנלים שלפניו.
**גודל האובדן:** 5,790 kWh (‏29.7% מתחת לצפוי: 13,689 במקום 19,479 kWh). חומרה: גבוהה.
**סיבות אפשריות:**
1. תקלות ברמת ה-string או ה-module במערך ה-DC, שהניטור לבדו לא מזהה [O&M Best Practices (NREL 2018), p. 74, section 9.1 DC Array Inspection].
2. לכלוך (soiling) על הפאנלים, במיוחד לכלוך לא אחיד [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
3. צל מצמחייה או מעצמים חדשים ליד המערך [O&M Best Practices (NREL 2018), p. 107, section Appendix B. PV O&M Cost Model Preventive Maintenance Service].
**בדיקות מומלצות:**
1. בדיקה חשמלית ידנית: open-circuit voltage, זרם עבודה או I-V curve tracing [O&M Best Practices (NREL 2018), p. 74, section 9.1.1 Manual Electrical Testing].
2. צילום תרמי אווירי, כדי לאתר strings או פאנלים חריגים [O&M Best Practices (NREL 2018), p. 76, section 9.1.2 Aerial Thermal Imaging].
3. בדיקה של לכלוך וצמחייה בשטח, וניקוי לפי הוראות היצרן [O&M Best Practices (NREL 2018), p. 25, section 5.7.1 Cleaning].
