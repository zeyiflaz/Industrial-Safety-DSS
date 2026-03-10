using Microsoft.EntityFrameworkCore;
using IndustrialSafetyAPI.Models;

namespace IndustrialSafetyAPI.Data
{
    // DbContext, veritabanı işlemlerini yöneten ana sınıftır.
    public class AppDbContext : DbContext
    {
        public AppDbContext(DbContextOptions<AppDbContext> options) : base(options)
        {
        }

        // Bu satır, SQL'de "Accidents" adında bir tablo oluşturulmasını sağlar.
        public DbSet<Accident> Accidents { get; set; }
    }
}