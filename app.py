from flask import Flask,render_template,request,redirect,url_for
from flask_mysqldb import MySQL

app = Flask(__name__)


app.config["MYSQL_USER"] ="root"
app.config["MYSQL_PASSWORD"] = "Pallavi28@"
app.config["MYSQL_HOST"] = "localhost"
app.config["MYSQL_PORT"] = 3306
app.config["MYSQL_DB"] = "inventory_db"

mysql = MySQL(app)

#Admin Page
@app.route("/")
def adminLog():
    return render_template("adminLogin.html")

@app.route("/dashBoard")
def dashBoard():
    return render_template("dashBoard.html")

#To save Admin data
@app.route("/saveAdmin",methods=['GET','POST'])
def saveAdmin():
    if request.method == 'POST':
        adminId = request.form['adminId']
        adminFull = request.form['adminFull']
        adminUser = request.form['adminUser']
        adminEmail = request.form['adminEmail']
        adminPass = request.form['adminPass']
        adminPho = request.form['adminPho']

        cursor = mysql.connection.cursor()
        sql = "insert into adminTable(adminId,adminFull,adminUser,adminEmail,adminPass,adminPho) values(%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(adminId,adminFull,adminUser,adminEmail,adminPass,adminPho))
        mysql.connection.commit()

    return redirect(url_for("dashBoard")) 

#Category
@app.route("/category")
def category():
    cursor = mysql.connection.cursor()
    cursor.execute("select * from categTable")
    category = cursor.fetchall()
    return render_template("category.html",category=category)

# Add category
@app.route("/addCategory")
def addCategory():
    return render_template("addCategory.html")



#Save category
@app.route("/saveCategory" ,methods=['POST'])
def saveCategory():
        cateId = request.form['cateId']
        cateName = request.form['cateName']
        cateDes = request.form['cateDes']
        catStatus = request.form['status']

        cursor = mysql.connection.cursor()
        sql ="insert into categTable (cateId,cateName,cateDes,status) values(%s,%s,%s,%s)"
        cursor.execute(sql,(cateId,cateName,cateDes,catStatus))
        mysql.connection.commit()

        return redirect(url_for("category"))

# Delete category
@app.route("/delete/<int:cateId>")
def DeleteCat(cateId):
    cursor = mysql.connection.cursor()
    sql= "delete from categTable where cateId= %s"
    cursor.execute(sql,(cateId,))
    mysql.connection.commit()

    return redirect(url_for("category"))

# Edit Category
@app.route("/edit/<int:cateId>")
def EditCat(cateId):
    cursor=mysql.connection.cursor()
    sql="select * from categTable where cateId = %s"
    cursor.execute(sql,(cateId,))
    category=cursor.fetchone()
    mysql.connection.commit()

    return render_template("editCate.html",category=category)

@app.route("/updateCat",methods=['GET','POST'])
def updateCate():
    if request.method == "POST":

        cateId = request.form['cateId']
        cateName = request.form['cateName']
        cateDes = request.form['cateDes']
        catStatus = request.form['status']

        cursor= mysql.connection.cursor()
        sql="update categTable set cateName=%s,cateDes=%s,status=%s where cateId=%s "
        cursor.execute(sql,(cateName,cateDes,catStatus,cateId))
        mysql.connection.commit()

    return redirect(url_for("category"))     


#Supplier

@app.route("/supplier")
def supplier():
    cursor = mysql.connection.cursor()
    cursor.execute("select * from suppTable")
    supplier=cursor.fetchall()
    return render_template("supplier.html",supplier=supplier)

@app.route("/addSupplier")
def addSupplier():
    return render_template("addSupplier.html")

@app.route("/saveSupplier",methods=['GET','POST'])
def saveSupplier():
    
        suppId = request.form['suppId']
        suppName = request.form['suppName']
        suppPho = request.form['suppPho']
        suppEma= request.form['suppEmail']
        suppAddr = request.form['suppAddr']
        suppGst = request.form['suppGst']
        suppSta = request.form['suppstatus']

        cursor=mysql.connection.cursor()
        sql= "insert into suppTable(suppId,suppName,suppPho,suppEmail,suppAddr,suppGst,suppstatus) values(%s,%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(suppId,suppName,suppPho,suppEma,suppAddr,suppGst,suppSta))
        mysql.connection.commit()

        return redirect(url_for("supplier"))

# Delete Supplier
@app.route("/deleteSupp/<int:suppId>")
def DeleteSup(suppId):
    cursor = mysql.connection.cursor()
    sql= "delete from suppTable where suppId= %s"
    cursor.execute(sql,(suppId,))
    mysql.connection.commit()

    return redirect(url_for("supplier"))

# Edit supplier
@app.route("/editSupp/<int:suppId>")
def EditSup(suppId):
    cursor=mysql.connection.cursor()
    sql="select * from suppTable where suppId = %s"
    cursor.execute(sql,(suppId,))
    supplier=cursor.fetchone()
    mysql.connection.commit()

    return render_template("editSupp.html",supplier=supplier)

#update Supplier
@app.route("/updateSupp",methods=['GET','POST'])
def updateSupp():
    if request.method == "POST":
        suppId = request.form['suppId']
        suppName = request.form['suppName']
        suppPho = request.form['suppPho']
        suppEmail = request.form['suppEmail']
        suppAddr = request.form['suppAddr']
        suppGst = request.form['suppGst']
        suppStatus = request.form['suppstatus']
        

        cursor= mysql.connection.cursor()
        sql="update suppTable set suppName=%s,suppPho=%s ,suppEmail=%s,suppAddr=%s,suppGst=%s,suppstatus=%s where suppId=%s "
        cursor.execute(sql,(suppName,suppPho,suppEmail,suppAddr,suppGst,suppStatus,suppId))
        mysql.connection.commit()

    return redirect(url_for("supplier"))


#Product

@app.route("/product")
def product():
    cursor = mysql.connection.cursor()
    cursor.execute("select * from prodTable")
    product=cursor.fetchall()
    return render_template("product.html",product=product)

#add product
@app.route("/addProduct")
def addProduct():
    return render_template("addProduct.html")

@app.route("/saveProduct",methods=['GET','POST'])
def saveProduct():
    
        prodId = request.form['prodId']
        prodName = request.form['prodName']
        prodCate = request.form['prodCate']
        prodPrice = request.form['prodPrice']
        prodQuan = request.form['prodQuan']
        prodStatus = request.form['prodStatus']
        prodDes = request.form['prodDes']

        cursor=mysql.connection.cursor()
        sql= "insert into prodTable(prodId,prodName,prodCate,prodPrice,prodQuan,prodStatus,prodDes) values(%s,%s,%s,%s,%s,%s,%s)"
        cursor.execute(sql,(prodId,prodName,prodCate,prodPrice,prodQuan,prodStatus,prodDes))
        mysql.connection.commit()

        return redirect(url_for("product"))
#Delete
@app.route("/deleteProd/<int:prodId>")
def DeleteProd(prodId):
    cursor = mysql.connection.cursor()
    sql= "delete from prodTable where prodId= %s"
    cursor.execute(sql,(prodId,))
    mysql.connection.commit()

    return redirect(url_for("product"))

# Edit Product
@app.route("/editProd/<int:prodId>")
def EditProd(prodId):
    cursor=mysql.connection.cursor()
    sql="select * from prodTable where prodId = %s"
    cursor.execute(sql,(prodId,))
    product=cursor.fetchone()
    mysql.connection.commit()

    return render_template("editProd.html",product=product)

#update PRoduct
@app.route("/updateProd",methods=['GET','POST'])
def updateProd():
    if request.method == "POST":
        prodId = request.form['prodId']
        prodName = request.form['prodName']
        prodCate = request.form['prodCate']
        prodPrice = request.form['prodPrice']
        prodQuan = request.form['prodQuan']
        prodStatus = request.form['prodStatus']
        prodDes = request.form['prodDes']
        

        cursor= mysql.connection.cursor()
        sql="update prodTable set prodName=%s ,prodCate=%s,prodPrice=%s,prodQuan=%s,prodStatus=%s,prodDes=%s where prodId=%s "
        cursor.execute(sql,(prodName,prodCate,prodPrice,prodQuan,prodStatus,prodDes,prodId))
        mysql.connection.commit()

    return redirect(url_for("product"))

if __name__ == "__main__":
    app.run(debug=True)




