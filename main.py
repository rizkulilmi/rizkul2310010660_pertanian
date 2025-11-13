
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
