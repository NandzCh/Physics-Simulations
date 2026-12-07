Pergerakan Harga aset ditentukan oleh persamaan diferensial stokastik:
$$dS_t = \mu S_t dt + \sigma S_t dW_t$$

Dengan menerapkan Lemma ito, kita mendapatkan solusi analitik untuk menghitung nilai aset pada waktu diskrit berikutnya:

$$S_{t + \Delta t} = S_t \exp\left({\left(\mu - 1/2 \sigma^2 \right)\Delta t + \sigma \sqrt{\Delta t} Z}\right)$$

Dimana parameter tersebut adalah:
- $S_t$ Harga aset pada waktu t
- $\mu$ (drift) ekspektasi return rata-rata
- $\sigma$ (Volatilitas) standar deviasi dari log-return historis
- $Z$ Variabel acak distribusi normal standar yang merepresentasikan Wiener Process

