# !/user/local/bin/python3
# -*- coding: utf-8 -*-

import csv
import sys
import os

#from constants import *
from utils.unicode_utils import titlestyle

SCHOOL_YEAR = {
    'Năm thứ nhất': '1', 'Năm thứ 2': '2', 'Năm thứ 3': '3','Năm thứ 4': '4', 'Năm thứ 5': '5', 'Học sinh THPT': 'THPT' , 'Khác': '6'
}
SCHOOL_CODE_LIST = [
    'BKHN', 'TNHN', 'XD', 'GTVT1', 'CNHN',
    'VINH', 'BKDN', 'KTDN', 'SPDN',
    'NNDN', 'BKHCM', 'TNHCM', 'KTLHCM',
    'GTVT2', 'DALAT', 'CTHO', 'NNHN', 'SPKTHCM', 'KHAC', 'UNK', 'YHN', 'THPT_VINH'
]

SCHOOL_CODE_ALL = {
    'Trường Đại học Bách khoa Hà Nội': 'BKHN',
    'Trường Đại học Khoa học tự nhiên, ĐHQG Hà Nội': 'TNHN',
    'Trường Đại học Xây dựng': 'XD',
    'Trường Đại học Y Hà Nội': 'YHN',
    'Trường Đại học Giao thông vận tải cơ sở I (tại Hà Nội)': 'GTVT1',
    'Trường Đại học Công nghệ, ĐHQG Hà Nội': 'CNHN',
    'Trường Đại học Vinh': 'VINH',
    'Trường Đại học Bách khoa, ĐH Đà Nẵng': 'BKDN',
    'Trường Đại học Kinh tế, ĐH Đà Nẵng': 'KTDN',
    'Trường Đại học Sư phạm, ĐH Đà Nẵng': 'SPDN',
    'Trường Đại học Ngoại ngữ, ĐH Đà Nẵng': 'NNDN',
    'Trường Đại học Bách khoa, ĐHQG TP Hồ Chí Minh': 'BKHCM',
    'Trường Đại học Khoa học tự nhiên, ĐHQG TP Hồ Chí Minh': 'TNHCM',
    'Trường Đại học Kinh tế Luật, ĐHQG TP Hồ Chí Minh': 'KTLHCM',
    'Trường Đại học Giao thông vận tải cơ sở II (tại TP Hồ Chí Minh)': 'GTVT2',
    'Trường Đại học Đà Lạt': 'DALAT',
    'Trường Đại học Cần Thơ': 'CTHO',
    'Trường Đại Học Ngoại Ngữ, ĐHQG Hà Nội': 'NNHN',
    'Trường Đại học Sư phạm Kỹ thuật TP Hồ Chí Minh': 'SPKTHCM',
    'Trường khác (ghi rõ dưới đây)': 'KHAC',
    'Vui lòng chọn trường': 'UNK',
	'Trường THPT Chuyên - Đại học Vinh' : 'THPT_VINH',
}

SCHOOL_CODE = {
    'sg': {
        'Trường Đại Học Ngoại Ngữ, ĐHQG Hà Nội': 'NNHN',
        'Trường Đại học Kinh tế Luật, ĐHQG TP Hồ Chí Minh': 'KTLHCM',
        'Trường Đại học Công nghệ, ĐHQG Hà Nội': 'CNHN',
        'Trường khác (ghi rõ dưới đây)': 'KHAC',
        'Vui lòng chọn trường': 'UNK'
    },
    'fr': {
		'Trường Đại Học Ngoại Ngữ, ĐHQG Hà Nội': 'NNHN',
		'Trường Đại học Công nghệ, ĐHQG Hà Nội': 'CNHN',
        'Trường Đại học Bách khoa Hà Nội': 'BKHN',
        'Trường Đại học Khoa học tự nhiên, ĐHQG Hà Nội': 'TNHN',
        'Trường Đại học Y Hà Nội': 'YHN',
        'Trường Đại học Xây dựng': 'XD',
        'Trường Đại học Giao thông vận tải cơ sở I (tại Hà Nội)': 'GTVT1',
        'Trường Đại học Vinh': 'VINH',
        'Trường Đại học Bách khoa, ĐH Đà Nẵng': 'BKDN',
        'Trường Đại học Kinh tế, ĐH Đà Nẵng': 'KTDN',
        'Trường Đại học Sư phạm, ĐH Đà Nẵng': 'SPDN',
        'Trường Đại học Ngoại ngữ, ĐH Đà Nẵng': 'NNDN',
        'Trường Đại học Bách khoa, ĐHQG TP Hồ Chí Minh': 'BKHCM',
        'Trường Đại học Khoa học tự nhiên, ĐHQG TP Hồ Chí Minh': 'TNHCM',
        'Trường Đại học Kinh tế Luật, ĐHQG TP Hồ Chí Minh': 'KTLHCM',
        'Trường Đại học Giao thông vận tải cơ sở II (tại TP Hồ Chí Minh)': 'GTVT2',
        'Trường Đại học Đà Lạt': 'DALAT',
        'Trường Đại học Sư phạm Kỹ thuật TP Hồ Chí Minh': 'SPKTHCM',
        'Trường Đại học Cần Thơ': 'CTHO',
        'Trường khác (ghi rõ dưới đây)': 'KHAC',
        'Vui lòng chọn trường': 'UNK',
		'Trường THPT Chuyên - Đại học Vinh' : 'THPT_VINH',
    }
}

SCHOOL_NB = {
    'Trường Đại học Bách khoa Hà Nội': '01',
    'Trường Đại học Khoa học tự nhiên, ĐHQG Hà Nội': '02',
    'Trường Đại học Xây dựng': '03',
    'Trường Đại học Giao thông vận tải cơ sở I (tại Hà Nội)': '04',
    'Trường Đại học Công nghệ, ĐHQG Hà Nội': '16',
    'Trường Đại học Vinh': '11',
    'Trường Đại học Bách khoa, ĐH Đà Nẵng': '05',
    'Trường Đại học Kinh tế, ĐH Đà Nẵng': '06',
    'Trường Đại học Sư phạm, ĐH Đà Nẵng': '07',
    'Trường Đại học Ngoại ngữ, ĐH Đà Nẵng': '08',
    'Trường Đại học Bách khoa, ĐHQG TP Hồ Chí Minh': '09',
    'Trường Đại học Khoa học tự nhiên, ĐHQG TP Hồ Chí Minh': '10',
    'Trường Đại học Kinh tế Luật, ĐHQG TP Hồ Chí Minh': '15',
    'Trường Đại học Giao thông vận tải cơ sở II (tại TP Hồ Chí Minh)': '14',
    'Trường Đại học Đà Lạt': '12',
    'Trường Đại học Cần Thơ': '17',
    'Trường Đại học Sư phạm Kỹ thuật TP Hồ Chí Minh': '18',
    'Trường Đại Học Ngoại Ngữ, ĐHQG Hà Nội': '19',
    'Trường khác (ghi rõ dưới đây)': '20',
    'Trường Đại học Y Hà Nội': '21',
    'Vui lòng chọn trường': '22',
	'Trường THPT Chuyên - Đại học Vinh' : '13',
}


def city(string1, string2):
    if string1 == '' or string2 == '':
        return ''
    else:
        return titlestyle(string1) \
                   .replace('Huyện ', '') \
                   .replace('Quận ', '') \
                   .replace('Thị Xã ', '') \
                   .replace(',', '-') \
               + "; " + string2

def father_mother_string (string1, string2, string3):
    if string1 == '' and string2 == '' and string3 =='':
        return ''
    else:
        string_res = string1 + ' - ' + string2 + ' - ' + string3
        string_res = string_res.replace(',',';')
        return string_res
    
def replace_comma (string):
    res = string.replace(',',';')
    return res

def transform_csv_to_list(filename):
    with open(os.path.abspath(filename), 'r', encoding='utf-8') as f:
        data = list(list(rec) for rec in csv.reader(f, delimiter=','))
        f.close()
    return data

def add_header():
    header = [ "Mã sinh viên", "Họ và Tên","Giới tính","Ngày sinh", "Sinh viên năm thứ", "Lớp", "Trường", "Địa chỉ", "Số điện thoại", "Email", 
              "Họ tên bố - Tuổi - Nghề nghiệp", "Họ tên mẹ - Tuổi - Nghề nghiệp", "Thành viên 1 - Mối quan hệ - Tuổi - Nghề nghiệp", 
              "Thành viên 2 - Mối quan hệ - Tuổi - Nghề nghiệp", "Thành viên 3 - Mối quan hệ - Tuổi - Nghề nghiệp", 
              "Thành viên 4 - Mối quan hệ - Tuổi - Nghề nghiệp", "Thành viên 5 - Mối quan hệ - Tuổi - Nghề nghiệp",
              "Thành viên 6 - Mối quan hệ - Tuổi - Nghề nghiệp", "Thành viên 7 - Mối quan hệ - Tuổi - Nghề nghiệp",
              "Thành viên 8 - Mối quan hệ - Tuổi - Nghề nghiệp", "Thành viên 9 - Mối quan hệ - Tuổi - Nghề nghiệp",
              "Hỗ trợ gần đây 1", "Hỗ trợ gần đây 2", "Hỗ trợ gần đây 3", "Hỗ trợ gần đây 4", "Hỗ trợ gần đây 5", 
              "Tiền học chính khóa", "Tiền nhà ở", "Tiền ăn hàng tháng", "Thu nhập bình quân của gia đình",
              "Tiền gia đình chu cấp", "Thu nhập từ làm thêm"]
    return header

# headers sample
# "Approval Status","Date","Họ và Tên","Giới tính","Ngày, tháng, năm sinh","Mã số sinh viên","Sinh viên năm thứ","Khoa/Ngành","Lớp","Trường","Số nhà, đường hoặc Thôn, xã","Quận, huyện, thị xã, thành phố (trực thuộc tỉnh)","Tỉnh/thành phố","Số nhà, đường hoặc Thôn, xã","Quận, huyện, thị xã (hoặc thành phố trực thuộc tỉnh)","Tỉnh/thành phố","Điện thoại","Email","Họ và tên bố","Tuổi","Nghề nghiệp","Họ và tên mẹ","Tuổi","Nghề nghiệp","Thành viên 1","Thành viên 2","Thành viên 3","Thành viên 4","Thành viên 5","Thành viên 6","Thành viên 7","Thành viên 8","Thành viên 9","Điểm xét tuyển đại học (ghi rõ từng môn)","Điểm trung bình học kì I năm thứ nhất (nếu có)","Điểm trung bình học kì II năm thứ nhất (nếu có)","Điểm trung bình học kì I năm thứ hai (nếu có)","Tổng điểm thi tốt nghiệp","Thành tích 1","Thành tích 2","Thành tích 3","Thành tích 4","Thành tích 5","Nơi bạn học phổ thông trung học","Bạn đã từng được nhận học bổng Đồng Hành chưa? Nếu có, ở kì nào?-Chưa từng","Bạn đã từng được nhận học bổng Đồng Hành chưa? Nếu có, ở kì nào?-Trước kì 35","Bạn đã từng được nhận học bổng Đồng Hành chưa? Nếu có, ở kì nào?-Kì 35","Bạn đã từng được nhận học bổng Đồng Hành chưa? Nếu có, ở kì nào?-Kì 36","Bạn đã từng được nhận học bổng Đồng Hành chưa? Nếu có, ở kì nào?-Kì 37","Bạn đã từng được nhận học bổng Đồng Hành chưa? Nếu có, ở kì nào?-Kì 38","Trong vòng 2 năm trở lại đây, bạn có được nhận hỗ trợ tài chính nào khác (ngoài học bông Đồng Hành) không ?","Hỗ trợ 1","Hỗ trợ 2","Hỗ trợ 3","Hỗ trợ 4","Hỗ trợ 5","Làm thêm (ghi rõ công việc, địa điểm và thời gian, ví dụ: gia sư tại Thủ Đức, 10 tiếng/tuần)","Các hoạt động tập thể, xã hội khác","a. Nhà ở","b. Đi lại","c. Tiền ăn","d. Tiền học chính khoá","e. Tiền học thêm","f. Vui chơi, giải trí","g. Các khoản khác","2. Thu nhập bình quân hằng tháng của gia đình","Gia đình","Học bổng","Tiền vay ngân hàng","Đi làm thêm","Khác (ghi rõ số tiền và nguồn)","4. Khó khăn lớn nhất khi bạn mới vào đại học:","Đóng tiền học: ","Nếu có, trong bao lâu?","Đóng tiền nhà: ","Nếu có, trong bao lâu?","Học thêm tin học, tiếng Anh: ","Nếu có, trong bao lâu?","Khác:","Bạn mong muốn nhận được gì từ Đồng Hành ngoài việc giúp đỡ tài chính?","Bạn gặp khó khăn gì trong quá trình làm hồ sơ xin học bổng Đồng Hành?","Bạn thấy việc liên lạc với Đồng Hành sau khi nhận học bổng sau khi nhận học bổng có cần thiết không? Nếu có, bằng hình thức nào?-Trao đổi qua thư điện tử","Bạn thấy việc liên lạc với Đồng Hành sau khi nhận học bổng sau khi nhận học bổng có cần thiết không? Nếu có, bằng hình thức nào?-Nhận bản tin Đồng Hành","Bạn thấy việc liên lạc với Đồng Hành sau khi nhận học bổng sau khi nhận học bổng có cần thiết không? Nếu có, bằng hình thức nào?-Thông qua trang web, diễn đàn","Bạn thấy việc liên lạc với Đồng Hành sau khi nhận học bổng sau khi nhận học bổng có cần thiết không? Nếu có, bằng hình thức nào?-Gặp gỡ ở Việt Nam","Bạn có đề đạt, nhắn gửi gì tới quỹ học bổng Đồng Hành?","Bạn chọn hình thức nào?","Khung thư","Hãy tải thư của bạn tại đây","Bảng điểm","Xác nhận hộ nghèo, hoàn cảnh khó khăn","Dành cho các giấy tờ khác","Nêu các giấy chứng nhận, giấy khen khác mà bạn có (trừ những tài liệu đã upload ở trên), cơ quan hoặc người cấp và thời gian kí. Bạn cần mang theo những tài liệu này trong buổi phỏng vấn.","Ảnh thẻ (tỉ lệ tốt nhất là 3x4)","Xác nhận-Tôi xác nhận mọi thông tin trên đây là đúng sự thật.","Quiz Score","Reference ID","IP","Country","Payment Amount","Payment Currency","Payment Completed","Coupon codes","Browser","Referrer","Form Host","Entry ID","Status"
def simplify(record, semester):
    new_record = [""] * 33
    fullname = titlestyle(record[1]).split(" ")
    new_record[0] = str(semester) + SCHOOL_NB.get(record[8], '21')
    new_record[1] = record[1]
    #new_record[2] = fullname[-1]
    new_record[2] = record[2]
    new_record[3] = record[3]
    new_record[4] = SCHOOL_YEAR[record[5]] if record[5] in SCHOOL_YEAR else ""
    new_record[5] = record[7].replace(',', ';')
    new_record[6] = SCHOOL_CODE_ALL.get(record[8], 'UNK')                       #school
    new_record[7] = city(record[11], record[12])                                #address
    new_record[8] = record[16]                                                  #phone
    new_record[9] = record[17]                                                 #email
    new_record[10] = father_mother_string(record[18], record[19], record[20])   #bố
    new_record[11] = father_mother_string(record[21], record[22], record[23])   #mẹ
    new_record[12] = replace_comma(record[24])                                  #người thân 1
    new_record[13] = replace_comma(record[25])                                  #người thân 2
    new_record[14] = replace_comma(record[26])                                  #người thân 3
    new_record[15] = replace_comma(record[27])                                  #người thân 4
    new_record[16] = replace_comma(record[28])                                  #người thân 5
    new_record[17] = replace_comma(record[29])                                  #người thân 6
    new_record[18] = replace_comma(record[30])                                  #người thân 7
    new_record[19] = replace_comma(record[31])                                  #người thân 8
    new_record[20] = replace_comma(record[32])                                  #người thân 9
    new_record[21] = replace_comma(record[55])                                  #hỗ trợ 1
    new_record[22] = replace_comma(record[56])                                  #hỗ trợ 2
    new_record[23] = replace_comma(record[57])                                  #hỗ trợ 3
    new_record[24] = replace_comma(record[58])                                  #hỗ trợ 4
    new_record[25] = replace_comma(record[59])                                  #hỗ trợ 5
    new_record[26] = record[67]                                                 #tiền học
    new_record[27] = record[63]                                                 #tiền ở
    new_record[28] = record[65]                                                 #tiền ăn
    new_record[29] = record[71]                                                 #thu nhập gia đình
    new_record[30] = record[72]                                                 #tiền gia đình chu cấp
    new_record[31] = record[75]                                                 #tiền làm thêm
    # last column is for result
    return new_record


def get_key_to_compare(item):
    return item[7].ljust(10, '0') + item[2].ljust(12, '0') + item[1].ljust(40, '0')


if __name__ == '__main__':
    data = transform_csv_to_list(sys.argv[1])
    semester = sys.argv[2]
    newdata = []
    if (len(sys.argv) <3):
        for i in range(1, len(data)):
        # do not add if there is no motivation letter
            if (data[i][89].strip() == "" and data[i][90].strip() == ""):
                res = simplify(data[i], semester)
                newdata.append(res)
    else:
        for i in range(1, len(data)):
        # do not add if there is no motivation letter
            if not (data[i][89].strip() == "" and data[i][90].strip() == ""):
                res = simplify(data[i], semester)
                newdata.append(res)   
    newdata = sorted(newdata, key=get_key_to_compare)
    header = [add_header()]
    newdata = header + newdata
    with open(sys.argv[1][:-4] + '_Necessary_Data.csv', 'w', encoding='utf-8') as fo:
        for i in range(len(newdata)):
            fo.write(newdata[i][0])
            for j in range(1, len(newdata[0])):
                fo.write(',')
                fo.write(str(newdata[i][j]))
            fo.write('\n')
    print("Successfully finished.")
