using IndustrialSafetyAPI.Data;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore;
using IndustrialSafetyAPI.Data;
var builder = WebApplication.CreateBuilder(args);


// Bağlantı cümlesini appsettings.json'dan çekip sisteme kaydediyoruz
// Bağlantı cümlesini çekiyoruz
var connectionString = builder.Configuration.GetConnectionString("DefaultConnection");

// SqlServer yerine Sqlite kullanıyoruz
builder.Services.AddDbContext<AppDbContext>(options =>
    options.UseSqlite(connectionString));

// Add services to the container.

builder.Services.AddControllers();
// Learn more about configuring OpenAPI at https://aka.ms/aspnet/openapi
builder.Services.AddOpenApi();

var app = builder.Build();
app.UseStaticFiles();

// Configure the HTTP request pipeline.
if (app.Environment.IsDevelopment())
{
    app.MapOpenApi();
}

app.UseHttpsRedirection();

app.UseAuthorization();

app.MapControllers();

app.Run();
