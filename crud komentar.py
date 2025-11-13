a#include "mainwindow.h"
#include "ui_mainwindow.h"
#include <QMessageBox>
#include <QDebug>

MainWindow::MainWindow(QWidget *parent)
    : QMainWindow(parent)
    , ui(new Ui::MainWindow)
{
    ui->setupUi(this);

    // === KONEKSI DATABASE SQLite ===
    db = QSqlDatabase::addDatabase("QSQLITE");
    db.setDatabaseName("data.db");

    if (!db.open()) {
        QMessageBox::critical(this, "Error", "Database gagal dibuka");
        return;
    }

    // Buat tabel jika belum ada
    QSqlQuery q;
    q.exec("CREATE TABLE IF NOT EXISTS mahasiswa("
           "id INTEGER PRIMARY KEY AUTOINCREMENT,"
           "nama TEXT,"
           "nim TEXT)");

    loadData();
}

MainWindow::~MainWindow()
{
    delete ui;
}

// === LOAD DATA KE TABLE ===
void MainWindow::loadData()
{
    ui->tableWidget->setRowCount(0);

    QSqlQuery q("SELECT * FROM mahasiswa");
    int row = 0;

    while (q.next()) {
        ui->tableWidget->insertRow(row);

        ui->tableWidget->setItem(row, 0, new QTableWidgetItem(q.value("id").toString()));
        ui->tableWidget->setItem(row, 1, new QTableWidgetItem(q.value("nama").toString()));
        ui->tableWidget->setItem(row, 2, new QTableWidgetItem(q.value("nim").toString()));

        row++;
    }
}

// === TAMBAH DATA ===
void MainWindow::on_btnTambah_clicked()
{
    QString nama = ui->txtNama->text();
    QString nim  = ui->txtNIM->text();

    if (nama.isEmpty() || nim.isEmpty()) {
        QMessageBox::warning(this, "Peringatan", "Nama & NIM wajib diisi");
        return;
    }

    QSqlQuery q;
    q.prepare("INSERT INTO mahasiswa(nama, nim) VALUES(:nama, :nim)");
    q.bindValue(":nama", nama);
    q.bindValue(":nim", nim);

    if (q.exec()) {
        QMessageBox::information(this, "Sukses", "Data berhasil ditambah");
        loadData();
    }
}

// === EDIT DATA ===
void MainWindow::on_btnEdit_clicked()
{
    int row = ui->tableWidget->currentRow();
    if (row < 0) {
        QMessageBox::warning(this, "Peringatan", "Pilih data yang akan diedit");
        return;
    }

    QString id   = ui->tableWidget->item(row, 0)->text();
    QString nama = ui->txtNama->text();
    QString nim  = ui->txtNIM->text();

    QSqlQuery q;
    q.prepare("UPDATE mahasiswa SET nama=:nama, nim=:nim WHERE id=:id");
    q.bindValue(":nama", nama);
    q.bindValue(":nim", nim);
    q.bindValue(":id", id);

    if (q.exec()) {
        QMessageBox::information(this, "Sukses", "Data berhasil diubah");
        loadData();
    }
}

// === HAPUS DATA ===
void MainWindow::on_btnHapus_clicked()
{
    int row = ui->tableWidget->currentRow();
    if (row < 0) {
        QMessageBox::warning(this, "Peringatan", "Pilih data yang akan dihapus");
        return;
    }

    QString id = ui->tableWidget->item(row, 0)->text();

    QSqlQuery q;
    q.prepare("DELETE FROM mahasiswa WHERE id=:id");
    q.bindValue(":id", id);

    if (q.exec()) {
        QMessageBox::information(this, "Sukses", "Data berhasil dihapus");
        loadData();
    }
}

QT_BEGIN_NAMESPACE
namespace Ui { class MainWindow; }
QT_END_NAMESPACE

class MainWindow : public QMainWindow
{
    Q_OBJECT

public:
    MainWindow(QWidget *parent = nullptr);
    ~MainWindow();

private slots:
    void loadData();
    void on_btnTambah_clicked();
    void on_btnEdit_clicked();
    void on_btnHapus_clicked();

private:
    Ui::MainWindow *ui;
    QSqlDatabase db;
};
