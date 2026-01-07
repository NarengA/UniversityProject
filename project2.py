import random

classes = {}
reservations = []

def time_to_minutes(time_str):
    parts = time_str.split(':')
    hours = int(parts[0])
    minutes = int(parts[1])
    return hours * 60 + minutes

def check_overlap(class_id, date, new_start, new_duration):
    new_end = new_start + new_duration
    for res in reservations:
        if res['class_id'] == class_id and res['date'] == date:
            old_start = res['start_min']
            old_end = old_start + res['duration']
            if new_start < old_end and old_start < new_end:
                return True
    return False

while True:
    print("\n--- منوی سیستم رزرو کلاس ---")
    print("۱. اضافه کردن کلاس")
    print("۲. نمایش کلاس‌ها")
    print("۳. ثبت رزرو جدید")
    print("۴. لغو رزرو")
    print("۵. نمایش رزروهای یک کلاس در یک روز")
    print("۶. نمایش رزروهای یک دانشجو")
    print("۷. گزارش‌ها")
    print("۸. خروج")
    
    choose = input("گزینه مورد نظر را انتخاب کنید: ")

    if choose == '1':
        name = input("شناسه کلاس (مثلا C101): ")
        if name in classes:
            print("خطا: این شناسه کلاس قبلاً تعریف شده است.")
        else:
            try:
                zarfiat = int(input("ظرفیت کلاس: "))
                if zarfiat <= 0:
                    print("خطا: ظرفیت باید یک عدد مثبت باشد.")
                else:
                    classes[name] = zarfiat
                    print(f"کلاس {name} با موفقیت ثبت شد.")
            except ValueError:
                print("خطا: لطفا برای ظرفیت فقط عدد وارد کنید.")

    elif choose == '2':
        if not classes:
            print("هیچ کلاسی در سیستم ثبت نشده است.")
        else:
            print("لیست کلاس‌های موجود:")
            for c_id in classes:
                print(f"شناسه: {c_id} | ظرفیت: {classes[c_id]}")

    elif choose == '3':
        try:
            std_id = input("شماره دانشجویی: ")
            c_id = input("شناسه کلاس: ")
            
            if c_id not in classes:
                print("خطا: کلاسی با این شناسه یافت نشد.")
                continue
                
            date = input("تاریخ (مثال: 2024-05-20): ")
            t_start = input("ساعت شروع (مثال: 14:30): ")
            duration = int(input("مدت زمان رزرو (دقیقه): "))
            
            if duration <= 0:
                print("خطا: مدت زمان باید مثبت باشد.")
                continue

            start_min = time_to_minutes(t_start)
            
            if check_overlap(c_id, date, start_min, duration):
                print("خطا: در این بازه زمانی تداخل وجود دارد.")
            else:
                res_code = "R" + str(random.randint(10000, 99999))
                res_data = {
                    'code': res_code,
                    'std_id': std_id,
                    'class_id': c_id,
                    'date': date,
                    'start_min': start_min,
                    't_display': t_start,
                    'duration': duration
                }
                reservations.append(res_data)
                print(f"رزرو با موفقیت انجام شد. کد رزرو شما: {res_code}")
        except:
            print("خطا در ورود اطلاعات. لطفاً فرمت ساعت و اعداد را رعایت کنید.")

    elif choose == '4':
        code = input("کد رزرو برای لغو: ")
        found_index = -1
        for i in range(len(reservations)):
            if reservations[i]['code'] == code:
                found_index = i
                break
        
        if found_index != -1:
            reservations.pop(found_index)
            print("رزرو مورد نظر با موفقیت حذف شد.")
        else:
            print("خطا: رزروی با این کد پیدا نشد.")

    elif choose == '5':
        c_id = input("شناسه کلاس: ")
        date = input("تاریخ مورد نظر: ")
        
        daily_res = []
        for r in reservations:
            if r['class_id'] == c_id and r['date'] == date:
                daily_res.append(r)
        
        if not daily_res:
            print("در این تاریخ هیچ رزروی برای کلاس مورد نظر وجود ندارد.")
        else:
            daily_res.sort(key=lambda x: x['start_min'])
            print(f"لیست رزروهای کلاس {c_id} در تاریخ {date}:")
            for r in daily_res:
                print(f"ساعت: {r['t_display']} | مدت: {r['duration']} دقیقه | دانشجو: {r['std_id']}")

    elif choose == '6':
        std_id = input("شماره دانشجویی را وارد کنید: ")
        student_res = []
        for r in reservations:
            if r['std_id'] == std_id:
                student_res.append(r)
        
        if not student_res:
            print("هیچ رزروی برای این شماره دانشجویی ثبت نشده است.")
        else:
            print(f"تاریخچه رزروهای دانشجوی شماره {std_id}:")
            for r in student_res:
                print(f"کد: {r['code']} | کلاس: {r['class_id']} | تاریخ: {r['date']} | ساعت: {r['t_display']}")

    elif choose == '7':
        if not reservations:
            print("هنوز هیچ رزروی ثبت نشده است.")
        else:
            class_counts = {}
            student_times = {}
            
            for r in reservations:
                c_id = r['class_id']
                s_id = r['std_id']
                d = r['duration']
                
                class_counts[c_id] = class_counts.get(c_id, 0) + 1
                student_times[s_id] = student_times.get(s_id, 0) + d
            
            best_class = ""
            max_res = -1
            for c in class_counts:
                if class_counts[c] > max_res:
                    max_res = class_counts[c]
                    best_class = c
            
            print(f"پررزروترین کلاس: {best_class} (با {max_res} رزرو)")
            
            all_students = list(student_times.items())
            for i in range(len(all_students)):
                for j in range(i + 1, len(all_students)):
                    if all_students[i][1] < all_students[j][1]:
                        all_students[i], all_students[j] = all_students[j], all_students[i]
            
            print("۳ دانشجوی برتر از نظر مجموع دقایق رزرو:")
            top_3 = all_students[:3]
            for s_id, total_m in top_3:
                print(f"دانشجو {s_id}: {total_m} دقیقه")

    elif choose == '8':
        print("با تشکر از استفاده شما. خروج از برنامه...")
        break
    
    else:
        print("گزینه نامعتبر است. لطفا عددی بین ۱ تا ۸ وارد کنید.")