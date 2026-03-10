namespace IndustrialSafetyAPI.Models
{
    public class Accident
    {
        public int Id { get; set; } // Her kazanın eşsiz numarası
        public DateTime AccidentDate { get; set; } // Kaza tarihi
        public string Department { get; set; } = string.Empty; // Departman
        public string AccidentType { get; set; } = string.Empty; // Kaza türü
        public string Severity { get; set; } = string.Empty; // Şiddet (Hafif/Ağır)
        public string Description { get; set; } = string.Empty; // Detaylı açıklama

        // Python analizinde kullanacağın sayısal bir risk skoru
        public double RiskScore { get; set; }
    }
}