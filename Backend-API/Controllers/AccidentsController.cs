using Microsoft.AspNetCore.Mvc;
using Microsoft.EntityFrameworkCore;
using IndustrialSafetyAPI.Data;
using IndustrialSafetyAPI.Models;

namespace IndustrialSafetyAPI.Controllers
{
    [Route("api/[controller]")]
    [ApiController]
    public class AccidentsController : ControllerBase
    {
        private readonly AppDbContext _context;

        // Veritabanı bağlantımızı (AppDbContext) bu Controller'a enjekte ediyoruz (Dependency Injection)
        public AccidentsController(AppDbContext context)
        {
            _context = context;
        }

        // GET: api/Accidents -> Tüm kaza verilerini listeler
        [HttpGet]
        public async Task<ActionResult<IEnumerable<Accident>>> GetAccidents()
        {
            return await _context.Accidents.ToListAsync();
        }

        // POST: api/Accidents -> Sisteme yeni bir iş kazası verisi ekler
        [HttpPost]
        public async Task<ActionResult<Accident>> PostAccident(Accident accident)
        {
            _context.Accidents.Add(accident);
            await _context.SaveChangesAsync();

            return CreatedAtAction(nameof(GetAccidents), new { id = accident.Id }, accident);
        }
    }
}