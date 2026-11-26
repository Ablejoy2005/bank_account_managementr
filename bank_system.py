import mysql.connector
class bank_management:
    def __init__(self):
        try:
            self.con=mysql.connector.connect(
                user='root',
                password='root',
                host='localhost',
                database='bank_management'
            )
            print('database connected successfully')
        except Exception:
            print('connection failed')
            self.con=None


    def create(self,id,customer_name,account_type,phone,balance):
        try:
            cursor=self.con.cursor()
            query='insert into account(id,customer_name,account_type,phone,balance) values(%s,%s,%s,%s,%s)'
            data=(id,customer_name,account_type,phone,balance)
            cursor.execute(query,data)
            self.con.commit()
            print('data inserted successfully')

        except Exception:
            print('failed to insert')



    def view(self):
        if self.con is None:
            print('database not connected')
            return
        cursor=None

        try:
            cursor=self.con.cursor()
            query='select * from account'
            cursor.execute(query)
            records=cursor.fetchall()
            if records:
                for rows in records:
                    print(rows)
            else:
                print('no records')
        except Exception:
            print('failed')
        finally:
            cursor.close()



    def search(self,value):
        if self.con is None:
            print('database not connected')
            return

        cursor=None
        try:
            cursor=self.con.cursor()
            if value.isdigit():
                query='select * from account where id=%s'
                cursor.execute(query,(value,))
            else:
                query='select * from account where customer_name like %s'
                cursor.execute(query,('%'+value+'%',))
            records=cursor.fetchall()

            if records:
                for rows in records:
                    print(rows)
            else:
                print('no records')
        except Exception:
            print('failed')
        finally:
            cursor.close()